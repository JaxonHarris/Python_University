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
  async function remember(handle) {
    const d = await db();
    await new Promise((res, rej) => {
      const tx = d.transaction('handles', 'readwrite');
      tx.objectStore('handles').put(handle, 'course');
      tx.oncomplete = res; tx.onerror = () => rej(tx.error);
    });
  }
  async function recall() {
    const d = await db();
    return new Promise(res => {
      const tx = d.transaction('handles', 'readonly');
      const get = tx.objectStore('handles').get('course');
      get.onsuccess = () => res(get.result || null);
      get.onerror = () => res(null);
    });
  }

  function set(next) {
    status = next;
    listeners.forEach(f => f(status));
  }

  async function init() {
    if (!window.showDirectoryPicker) { set('unsupported'); return status; }
    try {
      const h = await recall();
      if (!h) { set('none'); return status; }
      root = h;
      const p = await h.queryPermission({mode: 'readwrite'});
      set(p === 'granted' ? 'connected' : 'needs-permission');
    } catch (e) { set('none'); }
    return status;
  }

  // Must run from a click.
  async function connect() {
    if (!window.showDirectoryPicker) { set('unsupported'); return false; }
    if (root && status === 'needs-permission') {
      const p = await root.requestPermission({mode: 'readwrite'});
      if (p === 'granted') { set('connected'); return true; }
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
    await remember(course);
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
    const d = await dir(parts.join('/'), true);
    const f = await d.getFileHandle(name, {create: true});
    const w = await f.createWritable();
    await w.write(text);
    await w.close();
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

  async function list(path) {
    if (status !== 'connected') return [];
    try {
      const d = await dir(path, false);
      const names = [];
      for await (const [name, h] of d.entries()) names.push({name, kind: h.kind});
      return names;
    } catch (e) { return []; }
  }

  let pending = null;
  async function saveProgress(state) {
    if (status !== 'connected') return;
    // Coalesce quick saves.
    clearTimeout(pending);
    pending = setTimeout(() => {
      write('progress/progress.json', JSON.stringify(state, null, 1)).catch(e => console.warn(e));
    }, 400);
  }

  PU.folder = {init, connect, write, read, list, saveProgress, status: () => status,
               onChange: f => listeners.push(f), FOLDER_NAME};
})();
