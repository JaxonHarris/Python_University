"""Checks for published packs beyond foundations, using reviewed course code only."""
from hashlib import sha256
import re
import os
import subprocess
import sys
from tempfile import TemporaryDirectory
from unittest import TestCase
from tools.course_calendar import ROOT, read_schedule
from tools.packs import PACKS
from tools.study_lesson import render
from tools.add_lesson_nav import BLOCK as COURSE_BAR, QUIZ_BLOCK
from checks.private_material import needs_private_material

EXAMPLES={
    145: ('12649deff8e8155a5f4eb247edfdcaa71aacd6e82069030f14801e40e38b5d3e',["C1 ['E2']\nC2 []"]),
    146: ('196bf39c2e6cc3a6aa6757779dad37d9ffaa9a3528d294479bb25acbb4a672f1',["['appeal'] ['fallback']"]),
    147: ('21857e19215126b6c7f12443311b9bad7bbd88a8bd328a95d7610068e1b4a96e',["5 recheck"]),
    142: ('cceb849e2c85cfad2687fce8ee0bed089019276d7a5447dfc4001b6015167298',["1 320 520 -200\n3 960 960 0\n4 1280 1180 100"]),
    143: ('5bdcfbcedb1dbe12def0d68adae92ba295ef2a407aa548525d84decc19108a47',["40 240 60\n60 340 -40"]),
    144: ('24e66a87ca070dc8f1d075ea8646f448285723ae38a957b7d4e4e9fe72fb7988',["Short by 40 staff minutes this week.\n0 staff minutes remain this week."]),
    139: ('57cfe2083fed8f44101bf0c6729709add183b5ecc348ced5532e7f5d651cd169',["['notices', 'review']"]),
    140: ('ff3930e91f509ad3aa8db0800d1bfb357d8d308dd4bf8f93534ecc85b43746d0',["['no_review']\n['field_test']"]),
    141: ('83a21a7f0762dc551ba869c41117acab45b4e90a3b760613218d94b29dfa141d',["['export'] ['review']\nstop"]),
    136: ('50117d717466ab2b3cd8af4dcfa1119ca0d90ca9620b612bcb4460d81bff249d',["H None\nH L topic_mismatch"]),
    137: ('c5c85da1e5379bdda34f95e3510e74f9a74963fc903b6ba12745605e549d9654',["('valid', 'decided')\n('invalid', 'queued')"]),
    138: ('ce500ecfd6002e6c7f7f3c42d31b37f9efed13802647a0b7ab221511b2d67b5e',["4 2 0.75"]),
    133: ('69871b0febc6384c2acdce41248637358e25c268456c98ffb93f4c07073e5b8a',["kiosk 1 2 0.5\nweb 8 8 1.0"]),
    134: ('26fcdab872de9d9e6101e567500c90923513321a49f1af0983b5fff43aa4ae86',["1/2 3/4 25\n1/2 51/100 1"]),
    135: ('d4f29c8a926fee4ea32a0cb7975756d5f781b34b371a733ab4478d8af2ec3bad',["10 True\n5/2 False"]),
    130: ('5ac6a8549780e38c82c81afbd1c623c1303fb835a159cc027d6e6ec08c15b26f',["H 2 1\nL 2 1\n6"]),
    131: ('cac8442dea729526620900120fd13f164a619fa4de1f42f2eb6205f69d83951d',["0.75 0.5\nNone 0.0\n0.0 None\nNone None"]),
    132: ('420c150a2b7691be87428bad5ad0deaaf396195c7ebc4d97aaddb3fc97d22ed7',["0.5 0 2\n1.0 1 4"]),
    127: ('83f1fd18ea9310fac2848dd23d5818e032613e07df4f3db5c20f4b60107c1f87',["S1 1 False\nS2 1 False\nS3 2 True"]),
    128: ('4bf6f1b7e0605ae7114a921e753a011f783e1d28bd90f2d2d100ca37480269cc',["old False\nnext True\ndraft False"]),
    129: ('94cb6c031c259c682f47a2dfad75c94aeee60435a0b69bbe1343d2c87126e80a',["('18:00', ['B1', 'B2'])\nDESK\nDESK"]),
    124: ('0d9aa873ac8c9fb0c5b29daeffaed04535557dddd99d88e90b7b5a2b36aa5143',["H\nDESK\nL\nDESK"]),
    125: ('3d6ca67c0e16269c66e47c6c7ecdfef3ed0b41dd01fb2d6ed59193c4cdd604d9',["H\nDESK\nL\nDESK"]),
    126: ('9221d740017f182883d881ce8b679509b0a59e7a5c34e16eb3bc3358137c56d4',["DESK\nH\nDESK\nDESK"]),
    121: ('8496d0f9073687693f49895b54aab34c1545ec5c7abdfeb3dc293b2440836ff1',["{'branch': 'Bay', 'visits': 0}\nTrue False"]),
    122: ('21101d123567c3e12b8ce93eeda1d75e93d4f5b613175344d830a1fa0e7391f0',["2028-02-29\nFalse\nTrue\nTrue"]),
    123: ('9ae88ec2fb13fff407d9e4c0f12e96325394bcb1e324fec8f2cd81f47815d351',["cache 1\nprimary 0\nsnapshot unchecked"]),
    118: ('b40bac7e84658f3f8fc9dba30e153ac97c008eec7bc60a9d4dfefa3340aae6ad',["desk trace\ntrace snapshot"]),
    119: ('65aa942433c080ca6d2a4267d6f4b11f999c52ece6cdc1391018d32d96bee48b',["['visits']\n['token']"]),
    120: ('58dae6f23007d466244e4640860a9416c6ee6962c688f614877d65baa43c99e6',["[2, 2]\n[1, 1, 2]\n2"]),
    115: ('1c0734ef2a0cdf5103a50c5cd6102d87cbfcf69a174d06e2336266ac4df26b8c',["space\nunknown 1\nspace"]),
    116: ('77872a6078ae964f09cab5e4a4d72a9535b8ca6cccddc39d72e6bbc01041276e',["True\nTrue\n['B']"]),
    117: ('0339c7b11a0654d352e981a0fedf01708cf93a1620f5941ade0d4bcc2d391f02',["('R1', 'reserved')\nmissing result"]),
    112: ('66e21e2b513c4a909aef3c98f4f9305afb3fa2c5c3b2b8927c4f31b355efe699',["old 6 100 0.06\nnew 4 20 0.2"]),
    113: ('f563d011bd92815c52ee5d10febc0c8800d4e285462b7a3222ad0dfab2a23843',["['A', 'B', 'B', 'A']\n[(5, 'start'), (7, 'timeout')]"]),
    114: ('8648753fa2c70a21ea0ddf7142cbec795b11440d2f3ca59fd50b2a7f4ad13617',["True False\nTrue False\nTrue True\nFalse False"]),
    109: ('debdf09d4f4b76a98fa7548c6fd6311f496fcec22225d597f9d35535cc600675',["reserved\nnew\nconflict"]),
    110: ('548f999b2f92c0a01dbfb8aaa8eb51687c1c4fdf3398cbb2e6204c8340850083',["(2,)"]),
    111: ('5c9a52586ef32eb077c224c48a8deb9ef616ff6afe9617979b5c098d8796c540',["('Elm', 'reserved')\nNone"]),
    106: ('4a9d6569489977dd16635dc511796132751d40a9819c9393a5637ad08a1fbc9c',["0 2\n4 3"]),
    107: ('d98105676f48d7285de56e64d5b1d7d21de428c377fd1e69e748881d96873994',["50 usable\n50 late\nskip"]),
    108: ('e490f2719ef17fbbcb0e6bfb97b96186799af6c0dd42906748d009ac36cbc8cf',["9 skip\n10 probe\n10 skip"]),
    103: ('ff69d3a6859a5ea33b57611c3811d82232ca67abd0699dc759e5b5f6cbd782ad',["[1, 5] 2 5"]),
    104: ('8573e26c2102433b5102716aa139802bca0da8e688d1de0ebc48c6d9f68812e9',["199 1 -1 False\n200 1 0 True\n400 1 1 True\n400 3 -1 False"]),
    105: ('5f9dc91877789bab570b7a03fbdc4a2bd6f9d6d56f3efeb4491f429801b61e76',["[200]\n1 2 1"]),
    100: ('aa56f8cd12486a4659a4dffddc03d6f30f9a858ab2942d6394334014036a7746',["6 5 [1, 1, 1, 1, 1, 1]\n6 2 [0, 0, 0, 6, 5, 4]"]),
    101: ('91f9534ff2542bdf2f8352046ecca3a408dc15bec37a179b0e9ac7f403582cc6',["A 1\nB 1\nC 2\n[('D', 4)]"]),
    102: ('a77439c1ea90ad28231d800ba624f4e9b0d31dca35facaedbadea92944f0c986',["['A', 'B']\n1 2 0"]),
    97: ('88901381ebf7bf2af8311ae84b05c8afa044e97379006271f47c0ec74d180d1c',["full 2500000 2.5"]),
    98: ('6511f625d77202c7d66ffb89af489126bcefb078b7b8dac7d7e2dd6177c73802',["1 10 500\n5 10 500\n6 500 500"]),
    99: ('5e9bc836ab580fff42db2e2305f3390e9aa9b5f4ceed6206b176c0d6db602043',["50 20 52"]),
    94: ('34656fdaa865973254594fee0ac868626d8a91cea253a129a57f4b6dd0598d31',["[]\n['held']"]),
    95: ('b0f56c3a499e0d9d3234e6227894ef1f09909964d1d7cd716efd1904da8fd2c7',["True False\n0"]),
    96: ('65a0202b1e18c71d01031b7f5c077e08f243ffe74aaebb0d226e5eeaa21d2f9a',["incomplete comparison\n['B']"]),
    91: ('411fdaf777e769b99dffa58bd72b6cfa3a56960227bf7f6edd78e515351b3ac0',["(3, 2) True\n(3, 3) False"]),
    92: ('2f70572b4aec83a184d10f5fa99cd822fd3ab2b9b674ee075bfbb5e0c564800c',["full\nunknown\nspace\nTrue"]),
    93: ('13d2b73f3966cd44961ceb1eb33b3e3d0de0312db9d37a435acaddf00e542e29',["['branch', 'state'] open\nTrue"]),
    88: ('a8ab81d2da127227e34e0dcab4d95924444c22407dc18b14cdbf71e234c2d00c',["200 OK Content-Type\nb'open'\n200 b'open'"]),
    89: ('c7b943398b621be8fc959a0bff72198aeeb203c7fecef631abb5591045a10897',["['R1', 'R2'] outside\nR3 outside"]),
    90: ('316a833013061cd4c5a49e45f41d6bec03bfb7f5c12919ceec66e94135f1f786',["2 5 10\n0"]),
    85: ('caa09c69570f65fcedd9c1cf8742ae30489e1f82650661f7c1fef5ee54978834',["3 10"]),
    86: ('3e66501169d7257a1d0d0127d0ae8843e4d6ead28ebefe636eadac08b2e34dea',["Bay 7 11\nFalse"]),
    87: ('37e4b07ee0ac70815e915b5bb982836971b85826c7a211774f1d79419f830ece',["['west', 'east', 'west']"]),
    82: ('22cfcbe875057b7ed21b2b654057b854edc576ee18fe64c8149847a775df3211',["[(\"O'Hill\", 0)]"]),
    83: ('aa22bd7dba4133bf81c75f2616ad4658cf4ce74b3400926c088f36fa21b25f5b',["True\nFalse\nwrong size"]),
    84: ('a580a230a1f45dc44e9bccbe550fc33e0e145942496f9abcad1614665bae5101',["[('ink', '1'), ('sheet', '4')]\nhold\n[]\nhold"]),
    79: ('f5897f149fc1744cda5709f41906c19ff2200b5b64e4eda91da52218379ea4f3',["0\n3\n0\n2\ncounter closed\n('final', 2)"]),
    80: ('6a423fb035a925c6d3d3070ec6cb21e0ec7d2f2234bd93b4ebeb987088e5336c',["A 2\nB 4\nA 4\n[2, 6, 10]\n10\n[]"]),
    81: ('932e96d3f7b5bb71bbc112bbf4b5bfd3780ea1f12810c63418ce0bf4ea228c92',["build A\nbuild B\nbuild C\nbuild B\n1 4 2\n0"]),
    76: ('fb5f5ea0c4407e550e910aeaa15c0772971f8fc0614fc8ed20be74f0b543b958',["True\nDesk 7\nTrue\ncall failed"]),
    77: ('0ebb0e1f06dd7e5ed2940ad3f6f2adbde86d3406b2215792db7ad855afafed71',["['Copy', 'Branch', 'Reviewed', 'Receipt', 'object']\nBay checked receipt\nBay receipt"]),
    78: ('32edbbabe60a3f4f86360d840ff3e931399e232841ee185a6397e800e2e099c2',["['badge']\n[B7] False"]),
    73: ('6be5c558dbb9cfda1ddec96f398b0454efe061825169dfb3c4070b3550dcf214',["7 BK-007 b'BK-007'\nBK-009 False"]),
    74: ('8fb157943ec96bb6bba6fc4c69859f22f62fa6ba63b1f287f72876fb2a1ad0d8',["desk annex main\nannex main"]),
    75: ('7baa2d46d929fc4e420d95db529955abc9831122720affe4140bb562307575f8',["['status', 'summary'] []\n3 titles 3 titles ['built']"]),
    70: ('7eea836789deaa24b86533df1d2e55a3ad3ac333fd91609a076a41cdc38a52a5',["1\n1\n0"]),
    71: ('8abfbffd33b2feb7494c5f060ae33a23ea421c8b6270c53c41afda6e12b2ffba',["ValueError ['import_one', 'parse_row', 'to_count']\nNone\n4"]),
    72: ('938e3c17c2b40386cbecfd33b32317130daf1cfd1686422112f1f77e5e683f8c',["[2, 1, 2, 0]\n4"]),
    67: ('018c1908e3c008e7f5e68df917338da0e50bb17f1b3d75fc5e5dfd72d77dc4cc',["[]\n[]\n['name']"]),
    68: ('f630e8263bf0d199dcc0e1f525d13587f51654371783c0febfe53b552bd81800',["py3 none any True\ncp312 cp312 win_amd64 True\ncp312 none win_amd64 False"]),
    69: ('aef9edf39274bbf8a5c25c2ffe185d7ff6312ea445310948c7c97c19666a9159',["copy True 64\nrebuild False 64"]),
    64: ('e426511ecc4ec4c8d332186f5571ab8235858d712db773743e83e99b644f0b98',["shell True 2.1\neditor False missing"]),
    65: ('ce3b0e047c1b08f01f48158a8ba293969fdac85bf1f88fbf40999d935f962f7a',["(2, 10) False\n(2, 11) True"]),
    66: ('eff89f0bfd331b40f0f09671c5c73187c99e205acf6bb5c9ce141b48d5f2c2ea',["font 1.0 -\npreview - 1.0\nrenderer 2.11 2.10"]),
    61: ('49c92e1744e92fd0bc8325f7679af39a616d95b181ef754ba4b3b4b354da61a7',["['labels.py']\n['search.py']\n('B', 'D')"]),
    62: ('46f5fac4cd51fdc3bf0c4974bfed79a5b07e6143a8baf3bd4a51d0ec2e53333f',["3.0\n2.5\nFalse\n['restore test']"]),
    63: ('84f47d97115a530addfadd79213eb39f8b04798dc9a277d81a5e1adcb803f6a0',["0 True\nTrue False"]),
    58: ('673e0bbab78bb60cd0e249f4000ddb530de4ed4a05be1628335bdb334db4f56d',["200 {} Atlas\n404 {} None\n405 {'Allow': 'GET'} None"]),
    59: ('bae93c8d514fdf5fd79550cfd40a43d1f9eae89bd4c9d0cc20f153cd64a93371',["400 None 4\n422 None 4\n422 None 4\n204 None 0"]),
    60: ('1191b314bcc71d6209f892ac619b5d78f6da4b599cf2849c0929055f48f896c7',["WARNING meridian.books update 422\nupdate 204"]),
    55: ('d9eaf7c6399295cbf727d4c6459edc73171411f7a931e6f751b15ac34dc2b497',["Return a routing label for a book.\nMain/A7 Hill/B4\nMain/C1"]),
    56: ('8ea5e7a669647a38bd419b27139c6c880a9af2e206fc7bcd2214135a9e8c8468',["4 DOC1 copies"]),
    57: ('e980b9f7092489cf4309dc5b7efcde032721e19a35e29e467a7a0bf31b958eb2',["3\n2\n12 True True\n5 True True\n10 True False"]),
    52: ('60bbf8d5fa4d34f4afb1e6c430a9963f327613d99841d0472490025e9a7d6a02',["'Map '\n|Map     |007|  3.50|\n'River Atlas'\n|River   |1024| 12.38|\nRiver Atlas 12.375"]),
    53: ('97ad2f3b13fa0fdc691833496f1cb448849c194eedf41eddc1f57a05e9c0f963',["Map at [shelf pending]\nmissing shelf\nMap at $shelf\nMap at B4"]),
    54: ('632839d4e52100ca4d04cb99ad70dd763b25ec514a4eaea2eb8850e5329386ff',["<p>Maps &amp; &quot;Rivers&quot; &lt;East&gt;</p>\n{\"title\": \"Maps & \\\"Rivers\\\" <East>\", \"copies\": 2}\nTrue True"]),
    49: ('569b65dbcc5c0cfbe1d7f458eac3febba0c97200e5f00805d46d42eafc450b21',["True True True\nTrue False False\nTrue True False\nTrue True False\nTrue\nTrue False"]),
    50: ('3b7194c4f5fbf6f70c7d7d7877780e04bda088c26c58fdaef3d9555189a8eed1',["3 10 [B-07A] [B-07A]\nB 07 A\n14 20 [C-10] [C-10]\nC 10 None\n{'site': 'C', 'row': '10', 'rev': None}"]),
    51: ('5b14b5bd75214ca9d5eb5f1bc54134992c630f88c216d84f21f18cb072fb3de6',["Bay\\1:07, Ax2:09,Bay\\1/10,\n['Bay\\\\1:07', 'Ax2:09', 'Bay\\\\1/10', '']"]),
    46: ('8dd2bc098ac554a146f316a059620f0758accbec820aaa0669ceca0faf987daa',["True True\nEast M7 True\nEast"]),
    47: ('72a74bbcfc9c4a0b695c5d86431332c92a9e982c1cb7e7ddc69c4e706e9288dc',["width Card\nbranch Card\nready\nHill 12"]),
    48: ('0188b3e10cb97900a38aa9b2918f620476333b6d2feb82fd2848033f69a8f4af',["body\nbefore Card\nhook 2\nafter Card\nStamp Bay"]),
    43: ('61b75f52744b6b4e3c3b3363c9e3d8f674e9375ffa32f4176df22d9c97f50ffc',['East-1 Map\nWest-1 Atlas\nEast-2 Guide']),
    44: ('c734195fc54b78ec14c0d04923616752ffe076524924ea8ea2fea7c3d79d831e',["start lookup\nfound\n('Hill', 'M7')\nstart lookup\nmissing code\nlookup Locate one title."]),
    45: ('bdb8c73b601a2a74c8e94fb1d6367248f1ad1af9ed6198b8b2a7b1267dfd3202',['make desk\nmake book\napply book\napply desk\nready\nenter desk\nenter book\ndesk(book(MAP))']),
    40: ('8464dfec65068a4d7d8135f77ed80dcd8e4a046e7c83fc189bc9a243306ec50d',['unfinished\nLoans 3']),
    41: ('7f9ab23c1c53fa1b6c5c2889b1f0a707f0954561dc23c727d1ac811c11e579d1',['Meridian | 0 loans\nValueError\nTypeError\nMeridian | 4 loans']),
    42: ('9838e0a96afe6c41f463a183d5d2116088f95424b4f54c6fefc0f8d29103eae4',['[0]\n[Total 5]']),
    37: ('8157ebf7e04ee22e66149b9b15fc8e88b3aa89ae56cd6c542cb89a6e26b37676',
         ['1 1 True\n1 2 True\n2 3 True\n2 3 True\n65 A',"'  Bay-A  ' BayA\n0 -1 1\nTrue True"]),
    38: ('4286c06bcb313a06b974a6c20792ad14d50bd9f136938c5c9e42840588b0e0d6',['shelf 3\nShelfRangeError outside shelf range\ninvalid number\nattempts 3']),
    39: ('5682775b56a9264a665e3b79317d286fcfffd60b83e4612ca0a77616fb1f743e',["['Desk', 'Trim', 'Stamp', 'Ticket', 'object']\n'#A'\nTrue False"]),
    34: ('2a7296bf0fdabaa943dc9cdfe1d9c26a592cd3b1f3670f3cf0bb10d0ed164d17',["{'Hill': 5}\n{}",'8\n44']),
    35: ('6afb811aad54e5c7e45819b8f427ec3d83b826eb5ff4b961d5884f1fe5a63ce5',['']),
    36: ('39ac12129ec5d21869839b1a6accd5de8cc07e13fd09e4dad6c8b62cc3bc1035',["([('Z', 3), ('A', 3)], 1)"]),
    31: ('953d211ef9712468432ffb104c06491470d3770ea78f52506f471e925b7a3727',['0 0\n12 2\n13 3']),
    32: ('39a0ea9f4cb83232b2b9e028aab1cf881d422d8e6718dc060e1614c0ac22a087',["['branch', 'count']\n['Bay, East', '4'] 5\n['Hill', '0'] 1"]),
    33: ('d4293a69b51b37323834952b2a90f6484259b07089cf077694498a203dffb49f',['Bay East False\nHill True']),
    28: ('9d6b6b5288b9b2d028da0e220859adcdb400c0b2884a22785031407072f537ef',['Loan B4\nLoan K2 x3']),
    29: ('d3fb2cd7d9a2b6772b8ea745b8c6167c838dad575f6848cba985c030048c4015',['Cart count 0 0 False\nCart count 1 1 True']),
    30: ('8895f4e5257e773f765bfc7c864164a6f5789951a1c608f2f12cf6d2318b3f45',['accepted 2\nrejected\nrejected\naccepted 0','No batch received']),
    25: ('894cc2056fc865f1a8079336a0bb325a6a6890b14cebd7cb126ee18686f56a57',['M1 False\nM2 True']),
    26: ('1f8301db7c4a3d906d732aa736feb6b855538ef9285edf01f2172bbf331a6fda',['1 True False\n2 False False']),
    27: ('46e95cd4aa111e93bc410e71bb339ae5c5a75528f70b720d5fb7876304e67ab8',["Bay ['out']\nTrue","True False\n['out'] []"]),
    22: ('202b090ef6f4b6dcd5e5fb08864f57b050fc8ae01087d654485b123bfa03c518',
         ['[42, 17, 31, 17]\n[17, 17, 31, 42]\n4 5','None\n[17, 31, 42]\n[17, 31, 42]',"['11', '20', '3']\n[20, 11, 3]"]),
    23: ('2fba23e6a1a7fea48bfd02600834a804f7ca07872df5cffaefb6d978d878c6e3',
         ["6\n[('M4', 2), ('Z9', 6), ('A1', 6)]","[('Z9', 6), ('A1', 6), ('M4', 2)]\n[('Z9', 6), ('M4', 2), ('A1', 6)]","[('A1', 'Bay'), ('Z9', 'Bay'), ('M4', 'Hill')]"]),
    24: ('0bff264db8918fc583d53ce09d6fa3416c07e909b84195bc9f90edf26329d0dc',
         ['8\n17','enter 2\nenter 1\nenter 0\nleave 1\nleave 2\n2']),
    19: ('a75656e697d5837676f06f2fe74d4d96af85cc981e427fa4f5944d53c9834d03',
         ['(1, 2)\n(-1, 4)\n(-1, 0)', 'Found 17 after 1']),
    20: ('3ef6a77dcdbf02eeaf4298fb8eed9d8a27f6e6bd0d8670af872e5739ac7d4651',
         ['(4, 3)\n(-1, 3)']),
    21: ('f6bada3166d758d2bb26d540530a65789f3df8e5f0e083fff0b927150caee726',
         ['7 3\n15 4\n31 5']),
    16: ('6d9812d80b176b3319f6109164642e9460980f8c96b674d357b36de34860d2ac',
         ['2\n2\n0\nFalse','North 0 5\nWest 0 3\nNorth 5 7','West 2\nNorth 1']),
    17: ('18ae0cfb3861620fb2c63c2b80799e54adbc92f0ac43a1e1809893c3f3b10761',
         ["['Bay', 'Bay']", "['Bay', 'Bay']\n[12, 8, 16]", "{'Bay': 8, 'Pine': 4}\n{'Bay': 14}"]),
    13: ('393a1adda2481ac44f8679455301cae5ccb61d68c48f05df32ab2ce7f1d6db16',
         ["['B7', 'B2', 'B5']\n['B7', 'B2', 'B5']", "['B7', 'B2']\n['B5']", "['R8', 'R3']\n['R9', 'R3', 'R4']", "['A1', 'A3']"]),
    14: ('991f7d99d80e74ce159a2f2aeeb49ec0dfb84cf8a1cb649845ee1df3c1808251',
         ['West T4\nT4', "('T4', 'West') ('T4', 'East')", '1 4\nT4 West', 'West T4\nEast D9\nWest T4']),
    15: ('7caf49f3811a13f4054c3682d01b553b2eb8fc89f78848b964a91494d7f02631',
         ['3 2\nFalse\n3', "2\n{'B5'}\n{'Z1'}", "['K8', 'J1', 'C3']"]),
}


def reviewed(path,signature):
    raw=path.read_bytes()
    if sha256(raw).hexdigest()!=signature:
        raise ValueError('Review edited course examples before running')
    return re.findall(r'```python\n(.*?)\n```',raw.decode(),re.S)


def run(code, executable=sys.executable):
    with TemporaryDirectory(dir=ROOT) as directory:
        return subprocess.run([executable,'-B','-I','-S','-c',code],cwd=directory,timeout=5,
                              capture_output=True,text=True,check=True).stdout.rstrip()


@needs_private_material
class PackTests(TestCase):
    def test_publish(self):
        rows=read_schedule()
        dates={r['id']:r['date'] for r in rows}
        for i,(hw,title) in enumerate(PACKS,1):
            end=dates['class-L%03d'%(3*i)]
            self.assertLess(end,dates['homework-HW-%03d'%hw])
            lab=dates['lab-Week-%d'%i]
            self.assertLess(dates['homework-HW-%03d'%hw],lab)
            self.assertEqual(lab,dates['quiz-Week-%d'%i])
            self.assertEqual([r['type'] for r in rows if r['date']==lab],['lab','quiz'])
        for n in range(13,len(PACKS)*3+1):
            row=next(r for r in rows if r['id']=='class-L%03d'%n)
            src=ROOT/f'lessons/src/class_{n:03}.md'
            output=ROOT/f'lessons/week_{(n-1)//3+1:02}/class_{n:03}.html'
            self.assertEqual(render(src.read_text(),row),COURSE_BAR.sub('',output.read_text()))

    def test_code_in_lessons_and_handouts(self):
        from html import unescape
        for n in range(13, 3*len(PACKS)+1):
            folder = ROOT/f'lessons/week_{(n-1)//3+1:02}'
            src = (ROOT/f'lessons/src/class_{n:03}.md').read_text()
            expected = re.findall(r'```python\n(.*?)\n```',src,re.S)
            for path in [folder/f'class_{n:03}.html', folder/f'lesson_{n:03}_printable.html']:
                html = path.read_text()
                actual = [unescape(s) for s in re.findall(r'<pre>(.*?)</pre>',html,re.S)]
                if src.startswith('---\nformat: deep\n'):
                    boxes = re.findall(r'```(python|runbox)\n(.*?)\n```',src,re.S)
                    if path.name.startswith('lesson_'):
                        expected = [code for kind,code in boxes]
                    else:
                        editors = [unescape(s) for s in re.findall(r'<textarea spellcheck="false">(.*?)</textarea>',html,re.S)]
                        self.assertEqual(editors, [code for kind,code in boxes if kind=='runbox'], path)
                self.assertEqual(actual, expected, path)
                self.assertNotIn('```', html, path)

    def test_demonstrations(self):
        for n,(signature,results) in EXAMPLES.items():
            snippets=reviewed(ROOT/f'lessons/src/class_{n:03}.md',signature)
            executable = sys.executable
            if n == 96 and sys.version_info < (3, 10):
                executable = os.environ.get('COURSE_PY312', 'python3.12')
            self.assertEqual([run(code, executable) for code in snippets],results)

    def test_quiz_pages(self):
        import json
        from tools.pack_quiz import render as quiz_page
        specs=sorted((ROOT/'lessons/src').glob('quiz_*.json'))
        self.assertTrue(specs)
        for path in specs:
            spec=json.loads(path.read_text())
            page=ROOT/f'lessons/week_{spec["pack"]:02}/quiz_week_{spec["pack"]:02}.html'
            self.assertEqual(quiz_page(spec),QUIZ_BLOCK.sub('',page.read_text()),path)
            self.assertIn(f'quiz_week_{spec["pack"]:02}.html',(page.parent/'README.md').read_text())

    def test_deep_runboxes(self):
        for n in range(13, 3*len(PACKS)+1):
            src = (ROOT/f'lessons/src/class_{n:03}.md').read_text()
            if not src.startswith('---\nformat: deep\n'):continue
            pairs = re.findall(r'^```runbox\n(.*?)\n```\n\n```output\n(.*?)\n```$',src,re.M|re.S)
            self.assertTrue(pairs, n)
            for code, shown in pairs:
                self.assertEqual(run(code), shown.rstrip(), n)

    def test_week05(self):
        src=reviewed(ROOT/'instructor/keys/week_05_keys.md','576d5bee03c00e58782e33b58867a3c6a469798fe0ba0f8c2e6326ce3e89df90')
        code='\n'.join(src)+'''
rows=[("A","North"),("B","South"),("A","North"),("A","North"),("Z","North")]
new=preview(rows,("B","North"))
assert len(rows)==5 and len(new)==6
assert branch_ids(rows,"North")==["A","A","A","Z"]
assert distinct_count(branch_ids(rows,"North"))==2
assert east_ids(rows)==set()
assert east_ids([("A","East"),("A","East")])=={"A"}
expected={"A","B"}
assert reconcile(rows,"North",expected)==dict(events=4,repeats=["A","A"],matched={"A"},missing={"B"},unexpected={"Z"})
assert reconcile(new,"North",expected)["missing"]==set()
assert reconcile([],"North",expected)["missing"]==expected
assert expected=={"A","B"}
'''
        self.assertEqual(run(code),'')

    def test_l018_and_week06(self):
        examples=reviewed(ROOT/'lessons/src/class_018.md','5ae5d1391cc3cc9d32643addbf412e15ef4c3d2fd9e1cea30191a41baca15ffb')
        demo='\n'.join(examples)
        self.assertEqual(run(demo+'\n'+demo+'''
with open("practice_summary.txt", encoding="utf-8") as report:
    assert report.read()=="Bay|7\\nHill|2\\nRejected|2\\n"
'''),"{'Bay': 7, 'Hill': 2} 2\n{'Bay': 7, 'Hill': 2} 2")
        hw,lab=reviewed(ROOT/'instructor/keys/week_06_keys.md','16c53f20f00ceb4015065a2490e926af8054887693e1dde1a46372d807a33d27')
        self.assertEqual(run(hw+'''
rows=[("A",2),("B",0),("A",5)]
assert total_by_site([])=={}
totals=total_by_site(rows)
assert totals=={"A":7,"B":0}
assert busy_sites(totals,7)==["A"]
assert below_target(totals,7)=={"B":7}
'''),'')
        for raw,expected in [
                ('Oak|4\n Lake | 0\nOak|6\n\nPine|003\nOak|2|1\nOther|5\nLake|-1\nPine|8',
                 'Oak|10\nLake|0\nPine|11\nBusy|2\nRejected|3\n'),
                (' \n\t','Busy|0\nRejected|0\n'),
                ('Confidential|bad\nOak|0001\nLake|10','Lake|10\nBusy|1\nRejected|2\n')]:
            code=f'with open("batches.txt","w",encoding="utf-8") as f: f.write({raw!r})\n'
            code+=(lab+'\n')*2
            code+=f'with open("closing.txt", encoding="utf-8") as f: assert f.read()=={expected!r}\n'
            code+=f'with open("batches.txt", encoding="utf-8") as f: assert f.read()=={raw!r}\n'
            self.assertEqual(run(code),'')

    def test_search(self):
        source=reviewed(ROOT/'instructor/keys/week_07_keys.md','3afdfcbc0e43a2c030e4095ce7a25785df72425d2a516d5982767a71bc2d700b')[0]
        code=source+'''
for n in range(65):
    ids=list(range(0,n*2,2))
    for target in range(-1,n*2+1):
        pos=ids.index(target) if target in ids else -1
        assert first_scan(ids,target)==(pos,pos+1 if pos>=0 else n)
        assert last_scan(ids,target)==(pos,n)
        found,count=binary(ids,target)
        assert found==pos and (1 if n else 0)<=count<=n.bit_length()
        if target==n*2:assert count==n.bit_length()
assert first_scan([8,1,8],8)==(0,1)
assert last_scan([8,1,8],8)==(2,3)
assert binary([2,4,8,10],6)==(-1,2)
compare()
'''
        rows=run(code).splitlines()
        self.assertEqual(len(rows),12)
        for i,row in enumerate(rows):
            n,target,a,b,linear,binary=map(int,row.split())
            self.assertEqual(n,[7,15,31][i//4])
            self.assertEqual(a,b)
            self.assertEqual(linear,[1,(n+1)//2,n,n][i%4])
            self.assertEqual(binary,1 if i%4==1 else n.bit_length())

    def test_queue_audit(self):
        src=reviewed(ROOT/'instructor/keys/week_08_keys.md','25c86a6c6f4bbd2cb4e6398611df3f75e698ea02918dcdf30a1d252a8177e96f')
        actual=run('\n'.join(src)+'''
queue=[("Z",3),("A",3),("M",3),("F",4)]
snapshot=queue.copy()
view=service_view(queue)
assert queue==snapshot and view==[("F",4),("Z",3),("A",3),("M",3)]
assert service_view([])==[]
assert initial_wait([],0)==0
for i,n in enumerate([0,3,8,17]):
    assert initial_wait([3,5,9],i)==n
for data in ([],[("F",4,3)],[("Z",2,1),("A",2,2),("M",2,99)]):
    for n in range(len(data)+1):
        assert books_recursive(data,n)==books_loop(data,n)==sum(r[2] for r in data[:n])
audit([("R8",4,2),("Z1",7,3),("A3",7,1),("F5",0,4),("C6",4,2)])
''').splitlines()
        self.assertEqual(actual[1],"Service ['Z1', 'A3', 'R8', 'C6', 'F5']")
        self.assertEqual(actual[2:-1],[f'{i} {n} {n} True' for i,n in enumerate([0,3,4,6,8,12])])
        self.assertEqual(actual[-1],'Preserved True')

    def test_week09(self):
        src=reviewed(ROOT/'instructor/keys/week_09_keys.md','3e719b1fc19b3274aff5b1e19da2e42315f9b317a8f12d21e5f3ea5110acfc31')
        result=run('\n'.join(src)+'''
room_trace()
events=[("M1","in"),("M1","out"),("M1","out"),("M2","out"),("M1","in"),("M2","hold"),("M9","out")]
original=events.copy()
report(events)
assert events==original
desk,n=replay([])
assert n==0 and desk["M1"].history is not desk["M2"].history
other,n=replay([("M1","out"),("M1","in"),("M1","in")])
assert n==1 and other["M1"].history==["out","in"] and other["M2"].history==[]
assert desk["M1"].history==[] and other["M1"].available
''').splitlines()
        self.assertEqual(result,['True True False','False True False','True False False','False False False','True False True',"M1 True ['out', 'in']","M2 False ['out']","Rejected 4"])

    def test_week10(self):
        src=reviewed(ROOT/'instructor/keys/week_10_keys.md','33e584ba3bdfb6eef274b959778fb5987028a477cdbd3380ba54b8d6b8455d4e')
        result=run('\n'.join(src)+r'''
assert check_bins()==(["A1","A1"],[])
for path,data in [('archive.txt',' M4 \n\nK9\n'),('empty.txt',''),('one.txt','Q8'),('repeat.txt','A\nA')]:
    with open(path,'x',encoding='utf-8') as out:
        out.write(data)
desk_report(['archive.txt','empty.txt','absent.txt'])
a=load_archive('archive.txt','Bay')
assert a.entry(0)=='M4' and a.entry(1)=='K9'
assert str(load_archive('one.txt','Hill'))=='Hill | 1 entry'
assert load_archive('repeat.txt','West').entries==['A','A']
for i in (-50,-1,2,3):
    try:
        a.entry(i)
    except ValueError as exc:
        assert str(exc)=='invalid index'
    else:
        raise AssertionError(i)
try:
    load_archive('.','Bay')
except IsADirectoryError:
    pass
else:
    raise AssertionError('Unexpected file error suppressed')
''').splitlines()
        self.assertEqual(result,['Blue 2 Gold 0 1','Bay | 2 entries','rejected','found','found','rejected','Bay | empty']+['rejected']*4+['Unavailable'])

    def test_week11(self):
        from pathlib import Path
        hw,lab=reviewed(ROOT/'instructor/keys/week_11_keys.md','8c6c7253642fb27ed18071705f7508129febebe7a331b50c0121117802012bce')
        crates,=reviewed(ROOT/'lessons/src/class_031.md',EXAMPLES[31][0])
        delivery,=reviewed(ROOT/'lessons/src/class_033.md',EXAMPLES[33][0])
        with TemporaryDirectory(dir=ROOT) as folder:
            base=Path(folder)
            for name,code in [('crates',crates),('hw',hw),('lab',lab),('delivery',delivery.split('if __name__')[0]+'if __name__ == "__main__": main(None)')]:
                (base/(name+'.py')).write_text(code,encoding='utf-8')
            def command(*args,error=None):
                r=subprocess.run([sys.executable,'-B','-I','-S',*args],cwd=folder,timeout=5,
                                 capture_output=True,text=True)
                if error:
                    self.assertEqual(r.returncode,2,r.stderr)
                    self.assertIn(error,r.stderr)
                    self.assertEqual(r.stdout,'')
                else:
                    self.assertEqual(r.returncode,0,r.stderr)
                    self.assertEqual(r.stderr,'')
                return r.stdout.rstrip()
            self.assertEqual(command('-c','import sys; sys.path.insert(0, "."); import crates, hw, lab, delivery; print(crates.crates_needed(7))'),'2')
            self.assertEqual(command('delivery.py','Bay East','2','--minimum','2'),'Bay East True')
            command('delivery.py','Hill','-1',error='nonnegative')
            for n,expected in [(0,0),(6,0),(7,5),(13,5)]:
                self.assertEqual(command('hw.py',str(n)),str(expected))
            self.assertEqual(command('hw.py','7','--capacity','4'),'1')
            command('hw.py','-1',error='nonnegative')
            command('hw.py','7','--capacity','0',error='positive')
            sample='branch,count\n"Bay, East",4\nHill,2\n"Bay, East",0\nHill,bad\nHill,-1\n,8\nShort\n"Bay, East",3\n'
            path=base/'delivery example.csv'
            path.write_text(sample,encoding='utf-8')
            for branch,expected in [(None,'4 9 0 4'),(' Bay, East ','3 7 1 4'),('Hill','1 2 3 4'),('hill','0 0 4 4')]:
                flags=['--branch',branch] if branch else []
                self.assertEqual(command('lab.py',path.name,*flags),expected)
            self.assertEqual(path.read_text(encoding='utf-8'),sample)
            command('lab.py',path.name,'--branch',' ',error='blank branch')
            command('lab.py','missing.csv',error='missing input')
            for bad in ['', 'count,branch\n']:
                path.write_text(bad,encoding='utf-8')
                command('lab.py',path.name,error='invalid header')
            path.write_text('branch,count\n',encoding='utf-8')
            self.assertEqual(command('lab.py',path.name),'0 0 0 0')

    def test_week12(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_12_keys.md','a6d97fdc3906ce178b43978ae0cc0a5d407b4339a4375745c296d6c3857eff37')
        demo,=reviewed(ROOT/'lessons/src/class_035.md',EXAMPLES[35][0])
        cases=[(demo,2,None),(hw,5,None),(lab,5,None),
               (hw.replace('n <= 8','n < 8'),5,'ERROR: test_eight'),
               (lab.replace('tag = row[0].strip()','tag = row[0].strip()\n        self.totals.setdefault(tag, 0)'),5,'FAIL: test_first_valid')]
        with TemporaryDirectory(dir=ROOT) as folder:
            for src,count,fault in cases:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',src,'-v'],
                                 cwd=folder,timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {count} tests',r.stderr)
                self.assertEqual(r.returncode,1 if fault else 0,r.stderr)
                self.assertIn(fault or 'OK',r.stderr)
        review=(ROOT/'lessons/week_12/review.md').read_text()
        self.assertEqual(re.findall(r'^(\d+)\. ',review,re.M),list(map(str,range(1,13))))

    def test_week13(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_13_keys.md','9efec53d7775611df1783fe70f42e86f6a0425019905c4608f58ec37dac15625')
        broad=hw.replace('except ShelfError:', 'except OVER:').replace('except ValueError:', 'except ShelfError:').replace('except OVER:', 'except ValueError:')
        swapped=lab.replace('Printer(Clean, Limit)', 'Printer(Limit, Clean)')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,count,fault in [(hw,4,None),(lab,5,None),(broad,4,'FAIL: test_batch'),(swapped,5,'FAIL: test_sample')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],
                                 cwd=folder,timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {count} tests',r.stderr)
                self.assertEqual(r.returncode,1 if fault else 0,r.stderr)
                self.assertIn(fault or 'OK',r.stderr)
        self.assertEqual(run(lab.split('if __name__')[0]+r'''
assert Printer.__mro__ == (Printer,Clean,Limit,Base,object)
assert len("\u0301".encode("utf-8")) == 2
assert process(["ABCD\n", "e\u0301A", "e\u0301AB", "  \t"]) == (["ABCD","e\u0301A"],1,1,4)
'''),'')

    def test_week14(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_14_keys.md','02d72761548dfd598c540ab66a112a9f35cc3d9a65deddb933bd6f201fa90550')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,8,None),
                    (lab.replace('type(count) is not int','not isinstance(count, int)'),
                     8,'FAIL: test_boundary'),
                    (lab.replace('return str(count)','return "1"'),8,'FAIL: test_constant_is_wrong')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)
        self.assertEqual(run(lab.split('if __name__')[0]+'''
class Wrong(Report):
    def _body(self): return "x"
instance=Wrong()
try:
    instance.render(0)
except TypeError:
    pass
else:
    raise AssertionError()
class Spy(Board):
    def __init__(self):
        self.calls=[]
    def _body(self,count):
        self.calls.append(count)
        return super()._body(count)
s=Spy()
for value in [0,-1,True,4]:
    try:
        s.render(value)
    except (ValueError,TypeError):
        pass
assert s.calls==[0,4]
assert batch(Partner(),[False,-1,"0",0,0])==(["Partner 0","Partner 0"],3)
'''),'')

    def test_week15(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_15_keys.md','ac151694e6d31da80c01091399c8aaa925de0979aa5b15b89aa1c775da3b97f0')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,5,None),
                    (hw.replace("number += 1","number = 1"),4,"FAIL: test_alias"),
                    (lab.replace("return result","return str(result)"),5,"FAIL: test_identity")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week16(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_16_keys.md','8eb2b8a92026cca1fc637efa3dd345a26e2d58122b7e30212395e09a2300c84f')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,6,None),
                    (lab.replace("type(revision) is not int","not isinstance(revision, int)"),6,"FAIL: test_revision"),
                    (lab.replace("if key in Directory.entries:", "if False:"),6,"FAIL: test_duplicate"),
                    (lab.replace("super().__init_subclass__(**options)\n        cls.zone","super().__init_subclass__()\n        cls.zone"),6,"FAIL: test_extra")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week17(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_17_keys.md','5126da60684737d526798d8bb660254195b94259e5f425254e9d6e1b2175178f')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,5,None),
                    (hw.replace("[0-9]",r"\d"),4,"FAIL: test_boundary"),
                    (lab.replace("re.escape(old)","old"),5,"FAIL: test_literal"),
                    (lab.replace("> 120",">= 120"),5,"ERROR: test_limit")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week18(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_18_keys.md','fe851b46526d487c4c6c410a6713781644dd9bcb034a0a12b1f0c50402dbf3f8')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,5,None),
                    (hw.replace("type(count) is not int","not isinstance(count,int)"),4,"FAIL: test_count"),
                    (lab.replace('html.escape(record["title"])','html.escape(html.escape(record["title"]))'),5,"FAIL: test_exact"),
                    (lab.replace("len(value) > limit","len(value.strip()) > limit"),5,"FAIL: test_lengths")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week19(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_19_keys.md','cfe7295806e6a6f965d09055f81d9c37df3937dba8ec863f3bf292de637bbcae')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,5,None),
                    (hw.replace("branch.strip()", "branch"),4,"FAIL: test_padding"),
                    (lab.replace("count >= 10","count > 10"),5,"FAIL: test_edges"),
                    (lab.replace("ast.parse(source).body","ast.walk(ast.parse(source))"),5,"FAIL: test_scope")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week20(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_20_keys.md','3c410a7a3900f0b80c65b517f9dfd661889644b23de020aea9318c1e918fe4a5')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,3,None),(lab,5,None),
                    (hw.replace('{"Allow": "GET"}, None','{}, None',1),3,"FAIL: test_method"),
                    (lab.replace("type(value) is not int","not isinstance(value,int)"),5,"FAIL: test_bad_values"),
                    (lab.replace("log.warning(","log.info("),5,"FAIL: test_malformed"),
                    (lab.replace("status = 422","status = 422; stock['available'] = 8"),5,"FAIL: test_preserve")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week21(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_21_keys.md','4f25077045383bca7921ebeaa06c22444b64f2d870c04b78effc4d214b887727')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,3,None),(lab,4,None),
                    (hw.replace(".intersection(feature)",".union(feature)"),3,"FAIL: test_disjoint"),
                    (lab.replace("v is True","bool(v)"),4,"FAIL: test_values"),
                    (lab.replace("required.issubset(checks)","bool(checks)"),4,"FAIL: test_missing")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week22(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_22_keys.md','af33cf05217ba85c10975a7b80c1dbdd465e284445c238a1b08a26a41d828d1d')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,5,None),(lab,5,None),
                    (hw.replace("version < upper","version <= upper"),5,"FAIL: test_limits"),
                    (lab.replace("expected.keys() | observed.keys()","expected.keys()"),5,"FAIL: test_changes")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week23(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_23_keys.md','9c23653313b05f291fba24c6721a1a54b56407b10c1f6914246dddc6ce367466')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,5,None),(lab,6,None),
                    (hw.replace('("version" in project) == ("version" in dynamic)', '"version" not in project and "version" not in dynamic'),5,"FAIL: test_duplicate"),
                    (lab.replace("trusted is not True","not trusted"),6,"FAIL: test_numeric"),
                    (lab.replace("sha256(blob).hexdigest() != tested","False"),6,"FAIL: test_order")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week24(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_24_keys.md','e3cba857462575d26b866bd00444c71a95250dbf0df5851ef3a73a5a0d5df1f3')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,5,None),(lab,5,None),
                    (hw.replace("value >= limit","value > limit"),5,"FAIL: test_equal"),
                    (lab.replace("totals.get(code, 0) + count","count"),5,"FAIL: test_repeat"),
                    (lab.replace("for code in requests]","for code in sorted(requests)]"),5,"FAIL: test_order")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week25(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_25_keys.md','ae387a9e1bd0199c9df1c962e78b83f0fd3834f067c8780cd96c93ffbb372620')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,5,None),(lab,5,None),
                    (hw.replace("self.bay:02d","self.bay:d"),5,"FAIL: test_example"),
                    (lab.replace("len(set(codes))","len(codes)"),5,"FAIL: test_refresh"),
                    (lab.replace('vars(module).pop("summary", None)','getattr(module, "summary")'),5,"FAIL: test_cold")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week26(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_26_keys.md','5b937aa217f1da8c8cdd896dfb241375e2afbc5512915f7b237c7f7f2c138eab')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,6,None),
                    (hw.replace('"[" + super().render(code)', '"[" + Base.render(self, code)'),4,"FAIL: test_desk"),
                    (lab.replace("if not key or key in registry:", "if not key:"),6,"FAIL: test_duplicate"),
                    (lab.replace("return registry[key]()", "return registry[key]"),6,"FAIL: test_timing"),
                    (lab.replace("def new_family():\n    registry = {}", "def new_family(registry={}):"),6,"FAIL: test_isolation")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week27(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_27_keys.md','64b47c5e37d605e0bc13221e2c9d13338c5534544c682f70988af986654ed382')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,5,None),
                    (hw.replace("if value is None:", "if not value:"),4,"FAIL: test_zero"),
                    (lab.replace("maxsize=2","maxsize=3"),5,"FAIL: test_eviction"),
                    (lab.replace("chain.from_iterable(batches)", "list(chain.from_iterable(batches))"),5,"FAIL: test_stream"),
                    (lab.replace("chain.from_iterable(batches)", "sorted(chain.from_iterable(batches))"),5,"FAIL: test_report")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week28(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_28_keys.md','8d36987c24de26b4b2b27c890f52e80e26921382521d8adc336712b36a0afbe4')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,5,None),(lab,6,None),
                    (hw.replace("type(copies) is not int","not isinstance(copies, int)"),5,"FAIL: test_boolean"),
                    (hw.replace("len(text) > 96","len(text) >= 96"),5,"FAIL: test_limits"),
                    (lab.replace("is not True","!= True"),6,"FAIL: test_flag"),
                    (lab.replace("if missing:","if False:"),6,"FAIL: test_transitive")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_spawned_subtotal(self):
        code, = reviewed(ROOT/'lessons/week_29/README.md',
                         'f79165a6d9d040388c8bffca66a6bce2afe572c0078663d8bc2d0906ec9abd2a')
        with TemporaryDirectory(dir=ROOT) as folder:
            script = ROOT / folder / "branch_worker.py"
            script.write_text(code)
            result = subprocess.run([sys.executable, "-I", "-B", "-S", str(script)],
                                    cwd=folder, capture_output=True, text=True, timeout=12)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.strip(), "('Bay', 7)")
            self.assertFalse(result.stderr)

    def test_week29(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_29_keys.md','7f5c0c8599d95112e9595e754efdbc91d0bdffcb80100b9730c26c068dc062ac')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,5,None),(lab,6,None),
                    (hw.replace(" or key in received",""),5,"FAIL: test_duplicate"),
                    (lab.replace("Semaphore(limit)", "Semaphore(8)"),6,"FAIL: test_peak"),
                    (lab.replace("except LookupError:", "except Exception:"),6,"FAIL: test_error")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week30(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_30_keys.md','339b28dc552c406d998ccdb59caaaa658150e04f335ee44aa3ef3c3965a7c0a4')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,4,None),(lab,5,None),
                    (hw.replace('event.get("more_body", False) != (index < len(events) - 1)', "False"),4,"FAIL: test_flags"),
                    (lab.replace("current.reset(token)","pass"),5,"FAIL: test_restore"),
                    (lab.replace('if k != b"x-request-id"', "if True"),5,"FAIL: test_headers")]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week31(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_31_keys.md','d3b4ffbbb63f5d07883c1453defae2ebcc05050d17bde9e93d4ab6d1dcee7355')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('if seats == 0:', 'if False:'),2,'FAIL: test_labels'),
                    (lab.replace('row = read(code)','row = read("East")'),3,'FAIL: test_fields'),
                    (lab.replace('except TimeoutError:', 'except Exception:'),3,'FAIL: test_failures')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week32(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_32_keys.md','db1ccb7c2d99f51dcd69e50f4cfa4d34b6bbe9c7087ae8c8ca19956f76923e66')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('> 0:', '>= 0:'),2,'FAIL: test_bad'),
                    (lab.replace('if key in result or ', 'if '),3,'FAIL: test_feeds'),
                    (lab.replace('capacity - held', 'capacity + held'),3,'FAIL: test_compare')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week33(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_33_keys.md','e06c78b10d050b7d6bf5705b669ff3e4025d3f1bd1b9c318d4aedd1f6aec2037')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('/ 1_000_000','// 1_000_000'),2,'FAIL: test_order'),
                    (lab.replace('t > 100','t >= 100'),3,'FAIL: test_rank'),
                    (lab.replace('ceil(95', 'int(95'),3,'FAIL: test_rank')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week34(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_34_keys.md','0cf34ae9ac267df65b8822142e9d407bd0fb342016e736249baf4841fc087575')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('min(rate, waiting)', 'min(rate, waiting + incoming)'),2,'FAIL: test_empty'),
                    (lab.replace('popleft()', 'pop()'),3,'FAIL: test_burst'),
                    (lab.replace('len(line) < limit', 'len(line) <= limit'),3,'FAIL: test_limits')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week35(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_35_keys.md','6b31bbfed8f2cbf3661cebd06b83c05d19b1df745ef9ecc80ff535a77a489ed7')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('bad <= allowed', 'bad < allowed'),2,'FAIL: test_edges'),
                    (lab.replace('ms > 200', 'ms >= 200'),3,'FAIL: test_outcomes'),
                    (lab.replace('expected != results.keys()', 'len(expected) != len(results)'),3,'FAIL: test_coverage')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week36(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_36_keys.md','701354ab40bc1713756fc467f8e3e49779d13bbff3c2788452b609a066d20d07')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('elapsed <= budget', 'elapsed < budget'),2,'FAIL: test_deadline'),
                    (lab.replace('now < until','now <= until'),3,'FAIL: test_reopen'),
                    (lab.replace('if busy or ', 'if '),3,'FAIL: test_recover')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week37(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_37_keys.md','87bb556bb804520b037b0f5315705619b03b20093c4a036b9403225d5140f761')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('return number', 'return len(ledger)'),2,'FAIL: test_replay'),
                    (lab.replace('ROLLBACK','COMMIT'),3,'FAIL: test_interrupted'),
                    (lab.replace('qty>0','qty>=0'),3,'FAIL: test_refusal')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week38(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_38_keys.md','54d583ab2737719f0315057c02498fe0ccca8d03ea101d9025d31a1033f8f549')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('10 * bad >= total', '10 * bad > total'),2,'FAIL: test_edges'),
                    (lab.replace('e[:2]', 'e[0]'),3,'FAIL: test_trace'),
                    (lab.replace('entries != outcomes','False'),3,'FAIL: test_quality')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week39(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_39_keys.md','67d081c0c85165975c1b5e33f634fd39bb24d4b8641f87b96df86964493387d2')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('except TimeoutError:', 'except Exception:'),2,'FAIL: test_restore'),
                    (lab.replace('after - before > 5','after - before >= 5'),3,'FAIL: test_pairs'),
                    (lab.replace('if pair != (key, result):', 'if False:'),3,'FAIL: test_receipts')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week40(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_40_keys.md','ff04a3a0db14867a6ab71f2e772bc09a426cca2d24d31556b9615bfbf37c184c')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('sorted({target', 'sorted([target').replace('in fields})', 'in fields])'),2,'FAIL: test_copies'),
                    (lab.replace('size < 2', 'size <= 2'),3,'FAIL: test_groups'),
                    (lab.replace('observed - permitted', 'observed - required'),3,'FAIL: test_fields')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week41(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_41_keys.md','a2f2f06fecf0abc96fe24de61e51d29226f0850e623fef866363aa95c83d1717')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('count < 0', 'count <= 0'),2,'ERROR: test_output'),
                    (lab.replace('days) <= today','days) < today'),3,'FAIL: test_dates'),
                    (lab.replace('scope - observed.keys()', 'set()'),3,'FAIL: test_copies')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week42(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_42_keys.md','0f8d0b32311c3fc4fd4279f3db18da04c60f87dcd9890d779162d75217a064c3')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('text.casefold()', 'text'),2,'FAIL: test_known'),
                    (lab.replace('wrong += result != expected', 'wrong += 0'),3,'FAIL: test_errors'),
                    (lab.replace('if len(choices)', 'choices.discard(None)\n    if len(choices)'),3,'FAIL: test_routes')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week43(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_43_keys.md','4c46718a9ddae765d7d16c2c94afd1c3b1b233778ef8ea6c04302a44616a7d2f')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('end <= start', 'end < start'),2,'FAIL: test_invalid'),
                    (lab.replace('and approved and', 'and'),3,'FAIL: test_scope'),
                    (lab.replace('day < end','day <= end'),3,'FAIL: test_dates')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week44(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_44_keys.md','b202ab644aafb70f902a5c63bdec0dee2f7f2b58b866dfb347840d081f3c068b')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('if tp + fp else None','if tp + fp else 0'),2,'FAIL: test_values'),
                    (lab.replace('fn * 3','fn * 2'),3,'FAIL: test_edges'),
                    (lab.replace('fp * fp_cost','fp * 2'),3,'FAIL: test_fixtures')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week45(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_45_keys.md','fb03fe89b9e1a300110d721b9e10d036493bc13224d9191882d5196395cfaa2e')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('if p != "DESK"', 'if True'),2,'FAIL: test_channels'),
                    (lab.replace('delta >= Fraction', 'delta > Fraction'),3,'FAIL: test_boundary'),
                    (lab.replace('min(n,m)', 'max(n,m)'),3,'FAIL: test_boundary')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week46(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_46_keys.md','fb7c1e3bdcdcf390c979666eaf6af091a3861c283f4675ce37f7c33c81bbca9f')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('if original not in', 'if original in'),2,'ERROR: test_valid'),
                    (lab.replace(' - latest.count("offered")', ''),3,'FAIL: test_counts'),
                    (lab.replace('raise ValueError', 'return current'),3,'FAIL: test_invalid')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week47(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_47_keys.md','936dacb0f188a72812ac68a6e2f0ff08395de317931286d7d86db0fdb3d17da5')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('.strip()', ''),2,'FAIL: test_roles'),
                    (lab.replace('not evidence.strip()', 'not evidence'),3,'FAIL: test_gaps'),
                    (lab.replace('sorted(failed)', 'failed'),3,'FAIL: test_stop')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week48(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_48_keys.md','01a3e0d5facb6eeda8b5e90d6a39a8bea42b8035c33dddb6d93bb58a4efb9d72')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('available - needed', 'abs(available - needed)'),2,'FAIL: test_capacity'),
                    (lab.replace('min(margins)', 'max(margins)'),3,'FAIL: test_workload'),
                    (lab.replace('setup + weekly', 'setup * len(volumes) + weekly'),3,'FAIL: test_totals')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)

    def test_week49(self):
        hw,lab=reviewed(ROOT/'instructor/keys/week_49_keys.md','d06a0ef6660ab03927579b6cf019ac9ea703f1885a3f981eb45885b00130d518')
        with TemporaryDirectory(dir=ROOT) as folder:
            for code,n,fault in [(hw,2,None),(lab,3,None),
                    (hw.replace('refs - available', 'available - refs'),2,'FAIL: test_refs'),
                    (lab.replace('and v == version',''),3,'FAIL: test_phase'),
                    (lab.replace('if k in required and', 'if'),3,'FAIL: test_review')]:
                r=subprocess.run([sys.executable,'-B','-I','-S','-c',code,'-v'],cwd=folder,
                                 timeout=5,capture_output=True,text=True)
                self.assertIn(f'Ran {n} tests',r.stderr)
                self.assertEqual(r.returncode,int(bool(fault)),r.stderr)
                self.assertIn(fault or 'OK',r.stderr)
