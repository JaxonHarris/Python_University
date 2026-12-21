'use strict';
/* The course folder on disk. Chrome lets a page write to a folder the student
   picks once (File System Access API). The choice is remembered in IndexedDB;
   after a restart Chrome may ask again with one click.

   Everything the dashboard writes goes inside "Course Files for your AI":
     submissions/<item>/...        the student's submitted work
     progress/progress.json        a copy of saved progress
     grades/ai_grades.js           grades written by the student's own AI
     grading/...                   requests for the student's own AI */
(function () {
  const PU = window.PU = window.PU || {};
  const FOLDER_NAME = 'Course Files for your AI';
  let root = null;          // handle for "Course Files for your AI"
  let status = 'none';      // none | needs-permission | connected | unsupported
  const listeners = [];

  function db() {
    return new Promise((resolve, reject) => {
      const open = indexedDB.open('python-university', 1);
      open.onupgradeneeded = () => open.result.createObjectStore('handles');
      open.onsuccess = () => resolve(open.result);
      open.onerror = () => reject(open.error);
    });
  }
  // Small key-value store: the folder handle, and the full copy of saved progress.
  async function put(key, value) {
    const d = await db();
    await new Promise((res, rej) => {
      const tx = d.transaction('handles', 'readwrite');
      tx.objectStore('handles').put(value, key);
      tx.oncomplete = res; tx.onerror = tx.onabort = () => rej(tx.error);
    });
    d.close();
  }
  async function get(key) {
    const d = await db();
    return new Promise(res => {
      const req = d.transaction('handles', 'readonly').objectStore('handles').get(key);
      req.onsuccess = () => { d.close(); res(req.result == null ? null : req.result); };
      req.onerror = () => { d.close(); res(null); };
    });
  }

  // The remembered folder can be moved, renamed or deleted between visits.
  async function alive(handle) {
    try { await handle.getDirectoryHandle('app'); return true; } catch (e) { return false; }
  }

  function set(next) {
    status = next;
    listeners.forEach(f => f(status));
  }

  async function init() {
    if (!window.showDirectoryPicker) { set('unsupported'); return status; }
    try {
      const h = await get('course');
      if (!h) { set('none'); return status; }
      root = h;
      const p = await h.queryPermission({mode: 'readwrite'});
      if (p !== 'granted') set('needs-permission');
      else set(await alive(h) ? 'connected' : 'none');
    } catch (e) { set('none'); }
    return status;
  }

  // Must run from a click.
  async function connect() {
    if (!window.showDirectoryPicker) { set('unsupported'); return false; }
    if (root && status === 'needs-permission') {
      let p = 'denied';
      try { p = await root.requestPermission({mode: 'readwrite'}); } catch (e) { return false; }   // not from a click
      if (p !== 'granted') return false;
      if (await alive(root)) { hold = true; set('connected'); return true; }
      set('none');   // the folder moved: choose it again
    }
    let picked;
    try {
      picked = await window.showDirectoryPicker({id: 'python-university', mode: 'readwrite', startIn: 'documents'});
    } catch (e) { return false; }   // cancelled
    // Accept the course folder itself or "Course Files for your AI".
    let course = picked;
    if (picked.name !== FOLDER_NAME) {
      try { course = await picked.getDirectoryHandle(FOLDER_NAME); }
      catch (e) {
        throw new Error('That folder is not the course. Pick the folder that holds "Python University Dashboard.html", or the "Course Files for your AI" folder inside it.');
      }
    }
    try { await course.getDirectoryHandle('app'); }
    catch (e) { throw new Error('That "' + FOLDER_NAME + '" folder is missing its app folder. Pick the one from your Python University course.'); }
    root = course;
    await put('course', course);
    hold = true;
    set('connected');
    return true;
  }

  async function dir(path, create) {
    let h = root;
    for (const part of path.split('/').filter(Boolean)) h = await h.getDirectoryHandle(part, {create: !!create});
    return h;
  }

  async function write(path, text) {
    if (status !== 'connected') throw new Error('The course folder is not connected.');
    const parts = path.split('/');
    const name = parts.pop();
    try {
      const d = await dir(parts.join('/'), true);
      const f = await d.getFileHandle(name, {create: true});
      const w = await f.createWritable();
      await w.write(text);
      await w.close();
    } catch (e) {
      if (await alive(root)) throw e;
      set('none');
      throw new Error('The course folder was moved or renamed. Connect it again.');
    }
  }

  async function read(path) {
    if (status !== 'connected') return null;
    try {
      const parts = path.split('/');
      const name = parts.pop();
      const d = await dir(parts.join('/'), false);
      const f = await d.getFileHandle(name);
      return await (await f.getFile()).text();
    } catch (e) { return null; }
  }

  // A name that does not replace a different file already there: notes.txt, notes-2.txt, ...
  async function freeName(path, text) {
    const [, stem, ext] = path.match(/^(.*?)(\.[^./]*)?$/);
    for (let n = 1; ; n++) {
      const name = n === 1 ? path : stem + '-' + n + (ext || '');
      const old = await read(name);
      if (old == null || old === text) return name;
    }
  }

  async function list(path) {
    if (status !== 'connected') return [];
    try {
      const d = await dir(path, false);
      const names = [];
      for await (const [name, h] of d.entries()) names.push({name, kind: h.kind});
      return names;
    } catch (e) { return []; }
  }

  /* progress/progress.json follows every change. It stays on hold after the folder
     connects until app.js has compared the folder's copy with this browser's, so a
     new or cleared browser never overwrites real progress. */
  let pending = null, hold = true;
  async function saveProgress(state) {
    if (status !== 'connected' || hold) return;
    // Coalesce quick saves.
    clearTimeout(pending);
    pending = setTimeout(() => {
      if (hold) return;
      write('progress/progress.json', JSON.stringify(state, null, 1)).catch(e => console.warn(e));
    }, 400);
  }

  PU.folder = {init, connect, write, read, freeName, list, saveProgress, status: () => status,
               hold: on => { hold = on; }, onChange: f => listeners.push(f), FOLDER_NAME, db: {get, put}};
})();
