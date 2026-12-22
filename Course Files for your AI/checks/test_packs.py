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
    145: ('1b3ce0154cf240ff2554c5b8dbcb0e7ae4477a98c6d58c7be02d3635e6f54fe5',["C1 ['E2']\nC2 []"]),
    146: ('9ca62819f1331dae0aa33ca730d3afd9e404df648e686b36db78955e9199f025',["['appeal'] ['fallback']"]),
    147: ('c509dedd042fba2cf4876007a1fe6cef7f6e62da720d9587b79bc145664e89f1',["5 recheck"]),
    142: ('bd60220266314dd9f1ceacc10aca4d226ba41c7e7e54b26cdfb86a51af572a98',["1 320 520 -200\n3 960 960 0\n4 1280 1180 100"]),
    143: ('f60dcbbe2dcba6557408c11ee9a9337d6003ba1705d22a0ae5278d6e86615fb3',["40 240 60\n60 340 -40"]),
    144: ('84e43547a9e1d256b3a36ddad9e06a27df9fbfe580bac496b7c50642e799527b',["Short by 40 staff minutes this week.\n0 staff minutes remain this week."]),
    139: ('74a96e4a1c2b1be844a35fc698fb17b9aeb106f622a808969487e12822c27a82',["['notices', 'review']"]),
    140: ('f870d8479656de6bf1e360e0a8a33275ed8ad522f5f1eeaf5e8a3db283e360fe',["['no_review']\n['field_test']"]),
    141: ('7e87595dc1b0c26fa968dfb691500dd3e6d9f582e7707dc774250f2f46d0bc4e',["['export'] ['review']\nstop"]),
    136: ('4ead8a5cff4a9ebb8607f6d8da77ffdd66ee271edcd27e92bf159c29f69d0b18',["H None\nH L topic_mismatch"]),
    137: ('563a003d7853d00489a93b54133da55a74960b5bf3e0967840fea09ec4d5d117',["('valid', 'decided')\n('invalid', 'queued')"]),
    138: ('e6c2eb8791df325c67c06115856fd29fbfd6fa29f1506dd2e5fb1b64459a03c9',["4 2 0.75"]),
    133: ('4b32cc8dfe582c2e457ecc0ab92e579073e2d0108c683829969a4f9ce9222017',["kiosk 1 2 0.5\nweb 8 8 1.0"]),
    134: ('3fcb0b14149f5d4e1e5c49ad504e6ffdf793e858035db56cd87c29d1ba0a07fd',["1/2 3/4 25\n1/2 51/100 1"]),
    135: ('9a31bcefbf9b7b1f700a7155366aac5a65967dc0d53b92db1a9a527bec71a8f4',["10 True\n5/2 False"]),
    130: ('90a7d81ff8644aef64acdd49979f5ec9fa88ea9e12048319c1b0a3d316c98545',["H 2 1\nL 2 1\n6"]),
    131: ('1ee2dc1992ce1c8726c6c1fd1b5192fd02d178d9333fa1f32a97b025adb71587',["0.75 0.5\nNone 0.0\n0.0 None\nNone None"]),
    132: ('e6babc3dafe365aabbf64c64ee01686946d20d83451847ba635aee45fa47f069',["0.5 0 2\n1.0 1 4"]),
    127: ('4e9448dfb4f4a51d6f06db6054e2fbe40e8b3acb21d3c2c67ee30ca13b96bbcb',["S1 1 False\nS2 1 False\nS3 2 True"]),
    128: ('a81ee0ac0f8c3a03a86d8908c7bbbea60cbf537d2ca0173dccc7cc86d60e632e',["old False\nnext True\ndraft False"]),
    129: ('e4c4ca640c1ac8aadfb30abc7dfa5835e7d41b05e60e344d6c635dcc478c17b1',["('18:00', ['B1', 'B2'])\nDESK\nDESK"]),
    124: ('59d3ad235a68662277642c718bda5296a681f70fe01e63542aa35b1ef104b11e',["H\nDESK\nL\nDESK"]),
    125: ('2a7d5761ca431a60113617679038203eb2221099ac17ffef0996e0f934addd28',["H\nDESK\nL\nDESK"]),
    126: ('7902b43c6292371a5f01782558a72910b9c041e980ae38b0b5a2a5ac0190d285',["DESK\nH\nDESK\nDESK"]),
    121: ('41619c263cc01606f07a9ad609694e5e9c07673ad35511f494be5db7cc74a173',["{'branch': 'Bay', 'visits': 0}\nTrue False"]),
    122: ('b942cc2d560722b37e49ba68c02d3123010a267d8599c97115e72db2d09bd31b',["2028-02-29\nFalse\nTrue\nTrue"]),
    123: ('5333f2a4c0ecafa2d3b0236ee4f0531ea47f4d2d82a9aef6657b840268acc4ee',["cache 1\nprimary 0\nsnapshot unchecked"]),
    118: ('0b3d953ce0be59dd880ab662b1bbde77b6489e4808fe3c1da7766badd5d46b4e',["desk trace\ntrace snapshot"]),
    119: ('3d1913f148cefcc4cac45d9cc48f3f6e471b8dc250d7c7f8c5235a560a9dfdca',["['visits']\n['token']"]),
    120: ('fc578a7e562bd214022a4a5119c8b639a0d935fbe988142b6c6a083907d16629',["[2, 2]\n[1, 1, 2]\n2"]),
    115: ('4ac64573372e7e5c015e96b5a354bf78352b6bed17fc00788d933afeeb7a76b8',["space\nunknown 1\nspace"]),
    116: ('590319a42f908e39d84991949915f144d1e15e3fafef440817b17b0ae5315340',["True\nTrue\n['B']"]),
    117: ('9fecd578c93fc1649e7e40da4d8bd9c5b0920ad246dfa55515ac8850febd436d',["('R1', 'reserved')\nmissing result"]),
    112: ('6d23e6377702b564ce12b9efdd313610a43be86ed8f1be814a31431d1bf551c4',["old 6 100 0.06\nnew 4 20 0.2"]),
    113: ('8d388a50ae1e64505a2e665d904cb9cb38cb5722ce04f0a62196cff8477d1398',["['A', 'B', 'B', 'A']\n[(5, 'start'), (7, 'timeout')]"]),
    114: ('e5d33fb5ae37a837d19a6c5bb887051d8467c13bd507e7bf20d9828b40298687',["True False\nTrue False\nTrue True\nFalse False"]),
    109: ('83cea72ea56ef3a0490ff677e4a57a51882cd50f76c29b57dca1a4983ce55fbc',["reserved\nnew\nconflict"]),
    110: ('1d37b30f733375adba400533339b08b687e7f4b60a83a86025052c8a96722085',["(2,)"]),
    111: ('0a7fd5fd841707e4d8fff0523be806689d30c90e53d66e7e7a20d3a07e328505',["('Elm', 'reserved')\nNone"]),
    106: ('31c196a1cccaa669e381c4d479960b6a5b3a5789fb2c01735eb024b1f9f348ed',["0 2\n4 3"]),
    107: ('dd726832f0aebc5c2ea613162c0fff91f9c5dbc45680eceb645ac3360340d2ec',["50 usable\n50 late\nskip"]),
    108: ('fc688986afcd5ecf7a514463c7e3401c672857d25161c3ca5e276a516a6cb57d',["9 skip\n10 probe\n10 skip"]),
    103: ('4eae2e9c6c7cea24d6007a71c6182a4ad02761d94c5efd76209e3f5a6ea53ec5',["[1, 5] 2 5"]),
    104: ('b5a316b923ceab9b977ad8029ce1ac36926d1c38753e83dc0f25f7f3497b353d',["199 1 -1 False\n200 1 0 True\n400 1 1 True\n400 3 -1 False"]),
    105: ('662b6405b14be3d77104ee13dc9eb4d04aad31a9a57ba87083e9a19cf2078380',["[200]\n1 2 1"]),
    100: ('d277bda15a32777a87eb585de73c9ad0c7c0f8c16848001666e1cd835b193db3',["6 5 [1, 1, 1, 1, 1, 1]\n6 2 [0, 0, 0, 6, 5, 4]"]),
    101: ('0c3ae622ca450111deebc3a4843c7fecb5b79f8e0bdc290ba2b5e90351b17295',["A 1\nB 1\nC 2\n[('D', 4)]"]),
    102: ('ec81e839251ff28c1023d903264b68ddbf135155603a91dae5cd28680d4ab343',["['A', 'B']\n1 2 0"]),
    97: ('9419eff0aa8a752d3a574e60f3e8f804a42b699ee6b3dd81b6f3ed8b836d859c',["full 2500000 2.5"]),
    98: ('d0d6d656a9943205065b182a1fb0136699298e5baac39fba5221c105dcfdf736',["1 10 500\n5 10 500\n6 500 500"]),
    99: ('de5393f810ddab4e512bf89d279cf273f0c988a8d743f8aba7466a409cafaa23',["50 20 52"]),
    94: ('98c05fa6cc7499d5aa5acbfabc403c2e25d3a5542aba87f26eb8c6a8e1d1e504',["[]\n['held']"]),
    95: ('f0cefedfa29e745aab86713398729757d13fa406493f0b8821b38ef65d3c0372',["True False\n0"]),
    96: ('b79f076e544c6a2be8b8d1fdffce04fe7a54dd323d4920f729937784a59a1e44',["incomplete comparison\n['B']"]),
    91: ('ab7dc3b25e58696753be183c22bdf0cf5127ee727a4bc824a13ba8686bfeac8f',["(3, 2) True\n(3, 3) False"]),
    92: ('85d5273d8ceb65fbb99ddb7e17a8ccbfa8dc5ee2e595ed59af74718eb86bc2f4',["full\nunknown\nspace\nTrue"]),
    93: ('3342a16311a150be233937ad191b551b5102c7f7edf8f83781609137d08add9d',["['branch', 'state'] open\nTrue"]),
    88: ('e07e14dff5fc85f8487f6e3709f6a98ef815c2c6b09837a9ca115ef4b2d0bad7',["200 OK Content-Type\nb'open'\n200 b'open'"]),
    89: ('b2f5976823505c9a61f07223eb981f40f21726bbbc0b28f28cc2e280b9ad907d',["['R1', 'R2'] outside\nR3 outside"]),
    90: ('2e40cd1d0ae1f77445d602983f1385be7ab04c70fc3c5d462ff1f80d0502c356',["2 5 10\n0"]),
    85: ('ec3d64c7bed5b113f6e3fa203abba5cdbc92bdf4a375514d5a7aa08226964df0',["3 10"]),
    86: ('5b9996283839d823b06dc98ce70926ad6c01d2814f8c4df2f27bf05e0f4097d0',["Bay 7 11\nFalse"]),
    87: ('f2c41165c7387789c82e665d3943b9bac13715e609db95be66f93342a511d9e8',["['west', 'east', 'west']"]),
    82: ('843386c4236090ebc4ba5bcfac68f8d0b3523d0cce3c2cb657e023c1637d82dd',["[(\"O'Hill\", 0)]"]),
    83: ('824d9f1b997e64c3bc08dbfc324d49d9e379334a5a06a53ad8a19d39412da6fc',["True\nFalse\nwrong size"]),
    84: ('9b2d3815a10c0e94259bb230caafe66912c5a5c015704b2b6e8c67fc755f494b',["[('ink', '1'), ('sheet', '4')]\nhold\n[]\nhold"]),
    79: ('b8205a9d386b0d08fdd56d688ad797738975665196e9a54ad0485a0d6fbfb6de',["0\n3\n0\n2\ncounter closed\n('final', 2)"]),
    80: ('b84b5b97099589191e8837ec881a5c04434fa2cb1b1fe60e38d4ee9ab1f01fea',["A 2\nB 4\nA 4\n[2, 6, 10]\n10\n[]"]),
    81: ('9de4b235a6abfbae9f0126aa75d17858c03d717f38f4a0b98e76e60e6eb1f757',["build A\nbuild B\nbuild C\nbuild B\n1 4 2\n0"]),
    76: ('c593e858f3f7371e6ad7523c38c3fcd09915135b0569eaae8fe13e9abb8086c5',["True\nDesk 7\nTrue\ncall failed"]),
    77: ('f96264419a24a88cf44c1ca93e3b2bb060bfe5a0ceb89dc9e51f474a8c950a73',["['Copy', 'Branch', 'Reviewed', 'Receipt', 'object']\nBay checked receipt\nBay receipt"]),
    78: ('e9ba01214313f6e5fdf91e88ce3bb8d5e22979c043fde6510c0a2af54f0fd655',["['badge']\n[B7] False"]),
    73: ('37e90c28a0c6a314c3bec9a0c35eff1fd957f25187b6b74493d7c808576dd80a',["7 BK-007 b'BK-007'\nBK-009 False"]),
    74: ('96d0ae0696de8f6a229b9261728e445ec818839c2c102562858d98434c716424',["desk annex main\nannex main"]),
    75: ('1614c720aab71e130366c9e840270607b9935ceec0ba5f2337c56509aeeb42c8',["['status', 'summary'] []\n3 titles 3 titles ['built']"]),
    70: ('f090df479478b94eccfc899007ea4b9677a89f97396c807ddb2c73d4d40f879b',["1\n1\n0"]),
    71: ('191712bb578427d4445612d69a677bf96c1f1466cf0292175ff593aecaba5834',["ValueError ['import_one', 'parse_row', 'to_count']\nNone\n4"]),
    72: ('2e35e6a746252b71bda2c0f406b69f247e54ca3913e4cff511315e83b7c13d37',["[2, 1, 2, 0]\n4"]),
    67: ('47054b6952574a4d02ab40e78f6804fd39c12a6d3785b37362d2bb074984356e',["[]\n[]\n['name']"]),
    68: ('b7eafbbd9e9bcc218a4ecded223cda71470c1fa86876efce5649d96b12054482',["py3 none any True\ncp312 cp312 win_amd64 True\ncp312 none win_amd64 False"]),
    69: ('8fd20d249a80e003423fdcaa6080dc7700bd7c4842c165b1002ed774d1926103',["copy True 64\nrebuild False 64"]),
    64: ('279f061d5a62f29e176095f380c39c545da72de0b5bd9b7b512487f9ecf23f16',["shell True 2.1\neditor False missing"]),
    65: ('62dad45de4345269d5c808a8de08200e5b0db4dbdd6dceffe9da2206da1d4ba2',["(2, 10) False\n(2, 11) True"]),
    66: ('5f2a0abba274afc6d91c04e8e36fc21374a21ad2eff51c42ce7e140ad716068c',["font 1.0 -\npreview - 1.0\nrenderer 2.11 2.10"]),
    61: ('dae0bffaf7aaf7c099bae2602342a9aa774de48b51da4448261a8d7d7fd23679',["['labels.py']\n['search.py']\n('B', 'D')"]),
    62: ('82c2d6607e7b44493c804084a5b2a9a0e162960442b158a3c23b3fcef4adb426',["3.0\n2.5\nFalse\n['restore test']"]),
    63: ('2ce9c1bf15b1a3b785cf9cd9452686b7c0821f76ce9614dd480fbdea9eb291ae',["0 True\nTrue False"]),
    58: ('3a5d5761b8c1e4c6014a91e9ab4bbc68dbb9de0a8e6751434d4bb6fdfdd6607c',["200 {} Atlas\n404 {} None\n405 {'Allow': 'GET'} None"]),
    59: ('890b3ba26d1902389b32b2234420b905633ce54969062841bbd784cbf494aa1b',["400 None 4\n422 None 4\n422 None 4\n204 None 0"]),
    60: ('b4b660227ff80e571c94d9a3b472f2186da3f60411cdb3280ca95f381f6ecec0',["WARNING meridian.books update 422\nupdate 204"]),
    55: ('56d314a3443da92fb37fc9fd30044cbfcc4d60a0d47319fdbf73488a9ad70246',["Return a routing label for a book.\nMain/A7 Hill/B4\nMain/C1"]),
    56: ('ee6b94f811dde76353f53aeae679570d0c3ab2a3e980419a52d9fc17095bff83',["4 DOC1 copies"]),
    57: ('d41e3d927b46ec750a710f010ee9d053ca2e2facf9a5e9f1616e8a0dff8c690a',["3\n2\n12 True True\n5 True True\n10 True False"]),
    52: ('c29d15c930f51cbe4c4a7d0c892ac3ddd7a442cb495409243ea6c20c5b7f3b60',["'Map '\n|Map     |007|  3.50|\n'River Atlas'\n|River   |1024| 12.38|\nRiver Atlas 12.375"]),
    53: ('51ca31d4f8fee3b1ab64c2a7cc2fe24153c71ca2d2121d750c30b71a65b134a2',["Map at [shelf pending]\nmissing shelf\nMap at $shelf\nMap at B4"]),
    54: ('c948298afa6d336502c285ec05e7bd50503852f1d4f8f8b828b308982fe3caa9',["<p>Maps &amp; &quot;Rivers&quot; &lt;East&gt;</p>\n{\"title\": \"Maps & \\\"Rivers\\\" <East>\", \"copies\": 2}\nTrue True"]),
    49: ('bf53c70c4f54a72e0b63db43cf8381d7510a8c47a3af3efae608fb0cc7963a92',["True True True\nTrue False False\nTrue True False\nTrue True False\nTrue\nTrue False"]),
    50: ('f252af3539b53fc923393900de5d9e8f97580b60b0141100aa2468ca8fbfdda0',["3 10 [B-07A] [B-07A]\nB 07 A\n14 20 [C-10] [C-10]\nC 10 None\n{'site': 'C', 'row': '10', 'rev': None}"]),
    51: ('30b719bbd3768ab7ad67650c5dc9c3cc53586e0a37adfb61d4d5ef90ed8fe697',["Bay\\1:07, Ax2:09,Bay\\1/10,\n['Bay\\\\1:07', 'Ax2:09', 'Bay\\\\1/10', '']"]),
    46: ('8c5939c1fcd146901495dd4f927dc4638d2ea14b5496cb7f289269d13e3e6eeb',["True True\nEast M7 True\nEast"]),
    47: ('c27ac277fcb7cb2374f869828cd3bf6db53d28295cf1a97827b106e8b402b14c',["width Card\nbranch Card\nready\nHill 12"]),
    48: ('cc74947176f90e98c44b4ca4fd9aa17a2962f8a846875e89ed42b1459945befa',["body\nbefore Card\nhook 2\nafter Card\nStamp Bay"]),
    43: ('6c182dddd2344263dcfbd88dd8b44f5a6ee99a450a376696588ec23c37ac961d',['East-1 Map\nWest-1 Atlas\nEast-2 Guide']),
    44: ('d4ea8bfaafe9544d925bdb5263203d0510db820c98aac5f4ab224a7fb4b1732a',["start lookup\nfound\n('Hill', 'M7')\nstart lookup\nmissing code\nlookup Locate one title."]),
    45: ('86119d515b5b27940faef564e83a9d48c7b45c7f0cc6dd2e5733763767d3651d',['make desk\nmake book\napply book\napply desk\nready\nenter desk\nenter book\ndesk(book(MAP))']),
    40: ('a0f29ece29eed04d8f709147ef852f785fd4a5029b2fc12b5378fd21afc4e9c6',['unfinished\nLoans 3']),
    41: ('4becb739f08e274a2fca76ea09feacc76223350821f6cd83bb36ee201e440676',['Meridian | 0 loans\nValueError\nTypeError\nMeridian | 4 loans']),
    42: ('64a7e6fc177356661ccdb0623f065adc7fd252571443d1ac9cfee09bae563501',['[0]\n[Total 5]']),
    37: ('432d7c8d3eedd6aa2861dabdc5b375264a169530eedf1722fe98506277fba93a',
         ['1 1 True\n1 2 True\n2 3 True\n2 3 True\n65 A',"'  Bay-A  ' BayA\n0 -1 1\nTrue True"]),
    38: ('932d5e6c1fa703e1ca0aa03f13f6dbedd2104984a151976558d2487b9b14bbce',['shelf 3\nShelfRangeError outside shelf range\ninvalid number\nattempts 3']),
    39: ('ffe0fc33e22cd434b853e18a169849ed2198a9f5bf348e617515d4395bec1007',["['Desk', 'Trim', 'Stamp', 'Ticket', 'object']\n'#A'\nTrue False"]),
    34: ('dc3bb0dfd8889c1410eae4a7379d9ebaa8e4c32b1110db15ebb5ff4992a52bab',["{'Hill': 5}\n{}",'8\n44']),
    35: ('2120c5887d0664f1d5f00ea5c75814fa1936d19b9e4fc2312a997208502556bf',['']),
    36: ('261e1d47a1fa8347e533be6517d4f910ace55ed9bdb24d485f5d0989bc5ee1da',["([('Z', 3), ('A', 3)], 1)"]),
    31: ('669f0e5fdc10e14470d63638e424e8c86b66d77a5f43e09b3e63db4e87db02e8',['0 0\n12 2\n13 3']),
    32: ('df61308439c3f2ef2b88179ca229fa66380f7e5182aa635638d180d5717dda69',["['branch', 'count']\n['Bay, East', '4'] 5\n['Hill', '0'] 1"]),
    33: ('10949c6fedd8866650ae14145f969e0e3055ff0a59659e5a945cdcb2ea481080',['Bay East False\nHill True']),
    28: ('f0ad7b765db50e53e158ae7cc3442f7b87e8fd29d5a2d93c9cd29f51ef7baa31',['Loan B4\nLoan K2 x3']),
    29: ('873e3b6b363c282d1369ac2e05f27a2e5fef6f98320f27ca1ae0700fee203726',['Cart count 0 0 False\nCart count 1 1 True']),
    30: ('6706fe67adb92fb55af6373f2182d8d2f74b09e33fca144e2398c6fb62239586',['accepted 2\nrejected\nrejected\naccepted 0','No batch received']),
    25: ('64e310ccecfac760e787a3b42e59a18d107686b6efac7b5692aefbf5dbc48f0b',['M1 False\nM2 True']),
    26: ('b2bc63d91ba6791f169df1b6c1f3b0027c81be6d8b2a1c773a8206c166c536ca',['1 True False\n2 False False']),
    27: ('43d1911282905877c4f48433b14d47d3459420d90e12ee82023fee7de3dcbe8f',["Bay ['out']\nTrue","True False\n['out'] []"]),
    22: ('2b2f385ae6ca8bfdfe0a1f5dea0e58e2b99a83d6a2d3511395982d3b9f7ee508',
         ['[42, 17, 31, 17]\n[17, 17, 31, 42]\n4 5','None\n[17, 31, 42]\n[17, 31, 42]',"['11', '20', '3']\n[20, 11, 3]"]),
    23: ('d716af76ee3122e8d69406d49e870aa03a9769f50067a596e0af5fda6a9b6b56',
         ["6\n[('M4', 2), ('Z9', 6), ('A1', 6)]","[('Z9', 6), ('A1', 6), ('M4', 2)]\n[('Z9', 6), ('M4', 2), ('A1', 6)]","[('A1', 'Bay'), ('Z9', 'Bay'), ('M4', 'Hill')]"]),
    24: ('d7db6807ca1ddf6c4c560846869f65cbbc7a5d583686ef389fe0b67d2e300c35',
         ['8\n17','enter 2\nenter 1\nenter 0\nleave 1\nleave 2\n2']),
    19: ('39114133f26d188384eacf0ddd7ad0c4aa98d056c45d4305f4b1e904d71bfb39',
         ['(1, 2)\n(-1, 4)\n(-1, 0)', 'Found 17 after 1']),
    20: ('395b4ba59088eb2439fa3dec369cee937b8612e4a9961a4b0712fd68b5696a1e',
         ['(4, 3)\n(-1, 3)']),
    21: ('6081c10fc5776da441e954da1f5d773c4115148496d8241b77812a25ca2146d5',
         ['7 3\n15 4\n31 5']),
    16: ('62ab50ad2c1e3a8e51c3a86b3c09e8ddb2a31310ec1d595f56501c6dddb39534',
         ['2\n2\n0\nFalse','North 0 5\nWest 0 3\nNorth 5 7','West 2\nNorth 1']),
    17: ('aabcf31f1420e0f6b1927b18c8cdba161cd34a94e0a585c89de4f41c9c79513b',
         ["['Bay', 'Bay']", "['Bay', 'Bay']\n[12, 8, 16]", "{'Bay': 8, 'Pine': 4}\n{'Bay': 14}"]),
    13: ('be72e1da40b02b809e404205669affc07e6e619fa76dc9538d673f1c3d1712ea',
         ["['B7', 'B2', 'B5']\n['B7', 'B2', 'B5']", "['B7', 'B2']\n['B5']", "['R8', 'R3']\n['R9', 'R3', 'R4']", "['A1', 'A3']"]),
    14: ('46d0b521ac945cf0433a917de73b84a7a9e35dce9cb548c4c71cecc9082752de',
         ['West T4\nT4', "('T4', 'West') ('T4', 'East')", '1 4\nT4 West', 'West T4\nEast D9\nWest T4']),
    15: ('21b131a560f0fd3c74256c36c17f70431cdac2467c597a16c9cefb48e846455a',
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
        examples=reviewed(ROOT/'lessons/src/class_018.md','0fd6a23354391d3be59f0d4ac0551c164ea1e12fd2e536938587884b7d86e001')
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
        source='\n'.join(reviewed(ROOT/'instructor/keys/week_07_keys.md','7a6a0ff99987391282327687e45a843ee53fa1ee33dfbe209df554efae93d0ca')[:2])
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
                         '2b92ccffe020307320e82daa1aa95a597494b971af9acd7c83414bdc6ca33075')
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
