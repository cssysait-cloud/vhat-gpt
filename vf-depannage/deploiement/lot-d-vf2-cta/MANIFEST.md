# Lot D — VF-2 boutons visibles sans défilement et Refuser/Accepter au même style (après lot C ; remplace le lot A)

60 fichier(s). Source : `fichiers/` (même arborescence que `public_html/`).

> **Note sur `site.css` (ligne 59).** Le « SHA avant ce lot » indiqué, bb3284c1…, est celui de la production du 21/12. **Si le lot A est déjà en ligne, le SHA servi avant D sera 6ab49996…** (le `site.css` patché du lot A). Ce n’est pas une dérive de la production. Dans ce cas, pour annuler D, utiliser `retour-si-lot-A/site.css`.
>
> **58 fichiers HTML** (57 pages + 404.html), plus `site.css` et `site.js`.

| # | public_html | URL | SHA-256 attendu après envoi | SHA avant ce lot | SHA production copié le 21/12 |
|---|---|---|---|---|---|
| 1 | `public_html/index.html` | / | `9ae08a2430b90d9c6430fa120e5c7a3b0151fa51ba57c92d6e0c939898d6e29f` | `2761adb5dee4a4fd3709b546e28f8a389026f05c58d1ded4b004b91aa846dee8` | `ab4a6e30c7f3f3ab92634d4b0bf8b71f0b2a368bcccdcc33eb6cc0da67940937` |
| 2 | `public_html/404.html` | /404.html | `ef0c934a9966fc8fb6f5e9f321daa33d6bbae31cb7e73a9aa4c8dee809a404a8` | `08999080e1ad2d38116d6d16b4449e6a8ebb050493f6f0324ed4e84fd0a87fab` | `e2a4c42fe460b04e2973257057fcd4fabbe28a08d4518352b9436046f58ec07f` |
| 3 | `public_html/contact/index.html` | /contact/ | `f49515aca18626def3fe515074281967a3418214e457370ef3e11d0e90e0ca6f` | `1e0c3f3a5ea12a1d719cd5faba184d6f31dc1223cb6a2a12e6b15298f90a0f38` | `af406a86de58edf16b28f2706066f42ba32eea8b226144feb9aa09b521eaabe1` |
| 4 | `public_html/depannage-94/index.html` | /depannage-94/ | `99bdfbe508871fff3430827245804c6864339c5f912d3e843eed1f2ae46cbf29` | `ace3f032395e7e65c7987444e809531a01bc8c51244d699b4fa6f2d1110bb42e` | `07b67e243a94d5f2555e2ff9c78c1f680bfc2085401293725f20c468302eb43d` |
| 5 | `public_html/depannage-ablon-sur-seine/index.html` | /depannage-ablon-sur-seine/ | `b58c629c4d7becae3b93056d7105504c81a543a62ace5c81e2c5986397b8e1f1` | `207ac12326254c68371b27a140b81990ed6384f38bd56ec97a1a4cbb341f6856` | `0ffc7e9c223f47df9c30dc0cfe6ae9933b2cc15404f3c0b7fa8d8a77178833e9` |
| 6 | `public_html/depannage-alfortville/index.html` | /depannage-alfortville/ | `49b2dac282316abf62e67976e466c9db7c62f68ee8f32ab435a10bde968c99b4` | `7c42e8718f5afcbb8e27258217671ddccf341cd94fe7d9686d144b885d2494fd` | `eea7f455c42fa0d8ebf718a88983df6ccd8c6796a61efc0ab1bef84709633f83` |
| 7 | `public_html/depannage-arcueil/index.html` | /depannage-arcueil/ | `9302a254b62392d03e5aec395522ed5e57ac20168e85eb0bf9442d92db44d4f2` | `338d78535b9670e32f84e39bcf7e8b2c4341e3f5907abd91f272bd74aae19862` | `69c4d29933809f4d743df129b287d8036fd1feea4fc2e47510ee36e45fe72711` |
| 8 | `public_html/depannage-batterie/index.html` | /depannage-batterie/ | `c4b0778250b1773843f1a850426255519af43c65104d1995981a31b0f65b4f6b` | `91a1ae59e058ca17b0df717c95d37360f419bd216b23af656922d1e6968ef4fd` | `a6457a75b6efd9726974361acb5e42554f8aad33944ca822489f71ff714e0e6c` |
| 9 | `public_html/depannage-boissy-saint-leger/index.html` | /depannage-boissy-saint-leger/ | `685a868b81a53fe195ce6a845eb7ccccbcf98508b0f728c5fca44c94fe3c2407` | `f72ce9be4930ccb39ea0f5556a6abb0ed04d0c86480fd05c0646625b6235012c` | `47619a7009e2b527759dda14d7f1008dc9705160d0cd3be4afb7895f2e18e851` |
| 10 | `public_html/depannage-bonneuil-sur-marne/index.html` | /depannage-bonneuil-sur-marne/ | `4566ec73a184a3ff7a97d2971c5691a7d622a5b4ffd41139b49f056ffc069249` | `1b804ecf37470a85e660bdcbfd6af2d6861c1dc1f3c5cf6527f546122d75218e` | `b0b4ea4d383746e36c16a82ef1b1278f5f2fae9756e7a7fc1f2c180a4339a97a` |
| 11 | `public_html/depannage-bry-sur-marne/index.html` | /depannage-bry-sur-marne/ | `ad8c2f01d3db6e326fc6d9dfa8c03be1e01542f0a6f92fd14b76cdd8f180ced2` | `a6aa7be2a52af35dd69a50308aa2c355228f8399fa640cc8b8ac85dd788df25c` | `1aa1da24a60a09d0d7954b5b67558d858edd10c822e481b3885937c8b3ed7add` |
| 12 | `public_html/depannage-cachan/index.html` | /depannage-cachan/ | `c7288b2ebe6e2c9ecfd7442f0a7769d20b9b5ed72193b9a5262e0f8172868d76` | `4c03a7c1c9b4ab97cf613a0335b7e7c3a0aa13d10cd55f4acaae2db5bb0d2b92` | `9800f73576e3169f707576d6be6acc48fc33627bbe96113a89ecfa39b69ca3a1` |
| 13 | `public_html/depannage-champigny-sur-marne/index.html` | /depannage-champigny-sur-marne/ | `8b680fa56afbdc0ce7b3a2b9933243efe9fa49346f56953a88d31cb6b96ec701` | `46acecce8dd3b90c05ebe2467e11730e8c6df4e6e5a0b14306e5ee0479f089de` | `cbc9638bb418b604c4cd813c29d5c939fabdd60a8c90adf283b86c34aa8172e2` |
| 14 | `public_html/depannage-charenton-le-pont/index.html` | /depannage-charenton-le-pont/ | `bfc2e2e61c04d7e4456dab0d4063ba6332a8a4d3bd10023564b39eaed602a7a7` | `44ec3f158367c56a72935757739ada2c5b0c945dc73a31de3a62270089199830` | `a9ec5ab53d34cf9ea98c989a0ee181e2da13b3f193a793ab9a739742acf9a23b` |
| 15 | `public_html/depannage-chennevieres-sur-marne/index.html` | /depannage-chennevieres-sur-marne/ | `35fe26d89c5b6c76c5ded33cce5b7a91f341ea0254d0af8cb8cc7dfe9e37746d` | `121c98c32d7afeebc60526c8abecf63ac46bbcdcdb9f2b4415a39efaf9ef962e` | `25f1d47be9b4219804f52a0a0fb9ec9bb683fd18d78d3e69d929db19a6e62980` |
| 16 | `public_html/depannage-chevilly-larue/index.html` | /depannage-chevilly-larue/ | `e5a6f627065eb1c61ea9ec85abbdffca3098e99e5c1d97a24d6527f15afe6ada` | `2dad6930918dcb1e7fdc74b8201a4b1b26f533c7f19bcdcb2159544ec83636f6` | `25a9982a77ce34eda5ec9cc04cd848ca379c98c2ed43cf7049bd009fd1db6894` |
| 17 | `public_html/depannage-choisy-le-roi/index.html` | /depannage-choisy-le-roi/ | `c68fa523522a2a299cd5c0bb6fdcb97d37d787a270cfd48332d031cee1d34fe3` | `8f33e0c7a0a754aa0f0c6091514386cc307d29d47e778a7722392d4be1b90303` | `01c1e27d2abe34a3c7a3c6a2a6354477c5ef9567b93d8cc21fc3b74820940bb3` |
| 18 | `public_html/depannage-creteil/index.html` | /depannage-creteil/ | `8ab7f3218c3a825991097278df7d0e691fd7810b71bb990945270e2495cfe26c` | `96095c80b7f609a21825e394d73426b21fd7557e3d47b8d45eb24d6d59bd521d` | `bde32edd7b0de8c713ab898a1ad015850eb669030a387a83b18bb89de6eea552` |
| 19 | `public_html/depannage-fontenay-sous-bois/index.html` | /depannage-fontenay-sous-bois/ | `9408e352e10af130b408c7175666ec2355540a62635f498eca9f673c88821b4f` | `89f9c533af54f06c2509475a01dc2ced966bb7b0de18eefcacbd1d8d72659d34` | `77eaca7a54a76bae4246bce0d37393bd4fab1b026404ccfc300b5a3bd566479f` |
| 20 | `public_html/depannage-fresnes/index.html` | /depannage-fresnes/ | `d1b784d71dcd43ac3d6f5dd1a036b06c3a0c31268e46218eebc2dd0e9401230a` | `2254c3171491ef9352c8f13805cdbe75242219b79d3d97bdf7ff353bf311583f` | `8cb6f713875c6e25c9bb595d8a3efadbfbf1a3a925a426e158556df39405c6ea` |
| 21 | `public_html/depannage-gentilly/index.html` | /depannage-gentilly/ | `406cc3821fa505d443b783a214abd33be3a3026464fe30bf6655b65351b044d8` | `d19495e4c35f486c294fdf47df0983926e4cf748b97b388de6b82b4f425114f9` | `a8cec02cac6ffc2dff1d4aee8ec13a13522a27b180a4f91dcda4af6316f7917d` |
| 22 | `public_html/depannage-ivry-sur-seine/index.html` | /depannage-ivry-sur-seine/ | `e4aa60bc8434b48371d7fa69b5355832e8e1ec8b8988d1ae322a09f18b564593` | `348d5671031876fe9ca4fa379d569bab1d03dfb4f2ac0b167a9690f89d19b01c` | `ed5e6ad8d66593bfbba230eb289da2d604f70ba6a961a51143fffe96e00b3045` |
| 23 | `public_html/depannage-joinville-le-pont/index.html` | /depannage-joinville-le-pont/ | `2a2f6ed4f03fbb9001ce9f700e74e4701a4f118fe16ce5cd20473b25964712a1` | `205429eea580a7cd637a9edaefc517126cfd223f4e24062a6d33c84482a4ca1b` | `d06230b569fbd07eb328d522b928170161cbe0a630e60ecae397b9c063f5bb4a` |
| 24 | `public_html/depannage-la-queue-en-brie/index.html` | /depannage-la-queue-en-brie/ | `6f57382d0994bb4c7e92cd1c372c15bfb6a28da1ec8b41cd90825b7635361f31` | `15af83d0167c882ed4ef1212389cb5c10de9ff4d386d0be519369a98397e656d` | `4f1e17481868a31ad3364dfd1721b2236a8f67cdeb902752d809364cb0889005` |
| 25 | `public_html/depannage-le-kremlin-bicetre/index.html` | /depannage-le-kremlin-bicetre/ | `625fe0baef28e9a032e9a5e7a1b6120f29c5b2cc18a2001220e51d9ec197f921` | `611637734e37b9fd448954f81471434461de06339110fbac87b5d9536d87001b` | `db6bafc6e5c09746f23acfb66f4bcbbb7452ec68e0f0bfd4625788beb35126e2` |
| 26 | `public_html/depannage-le-perreux-sur-marne/index.html` | /depannage-le-perreux-sur-marne/ | `21276c4a9d88afaf475fba8c35cde99832fb397e2cb60b6f5229f07571da288c` | `b0566df5d31904df1e9e7682ecdca5ce2de66170b2daf5c65151da9f464e9697` | `67716a49cfbee32bd5d281ed2b1f7b8b762231c81d66225abd62feadd915ec58` |
| 27 | `public_html/depannage-le-plessis-trevise/index.html` | /depannage-le-plessis-trevise/ | `a3d589c07ffb2dc7c56449d4a25d4ebd4967879f63f12f91543bf2d892fac6b2` | `dbbe2b19f0ab841ab461353dea6007033ca9b6c9499fc8ddeeb6bc352f3d98a1` | `4e312910e4a08504e975f22815e02f6907b3860756737bdb0201921adf5dcc37` |
| 28 | `public_html/depannage-lhay-les-roses/index.html` | /depannage-lhay-les-roses/ | `b4666b4d55edaeafb2aa6e2c3363be058ce94a113457b73f78e4c338a88fa7a6` | `d697416bd84034b9a56c47f0d511c487abc8a1cafb90adef8bba6d4dfdb684de` | `a095a8ea5845b7be3e6f6b90c7b3319dd6a97b060e220ed1656e664981af07a2` |
| 29 | `public_html/depannage-limeil-brevannes/index.html` | /depannage-limeil-brevannes/ | `a3293a548073e74a3f1a420e0efc590985020f64ca163f4d61ef617873e269e3` | `83d87a6bd13e80d1a3c7468dfbccb73b40be3bea847773524caf3780d336f80a` | `4a5cb8b6bbaf8c3a2e3788f69f9c8762d9923a3fb17aa69261972886df2e50cb` |
| 30 | `public_html/depannage-maisons-alfort/index.html` | /depannage-maisons-alfort/ | `ade144deca0684c6b43e7577f13b9029a94761e15098b26987f475e520f9a818` | `0fcc0db86bdf41b364ed5739a547ec317f779d0242b8b9052956e47a5312f5ef` | `d32d4c37f888fdd40f37f70419a23cbfb6133ffb45e093ea844069c7af843f37` |
| 31 | `public_html/depannage-mandres-les-roses/index.html` | /depannage-mandres-les-roses/ | `a44209d0d90ee3ad90ea41a3b4dc4f537b9a20f9676c79e03eba013b812a3eb1` | `3d0afd226a5800c88e7488a18744630c7298a55f677b9809fbdc9f4b8096793a` | `b22625fd6c17695c9f6a547dd73197570d0273d169a398cc12ab36377c3729b4` |
| 32 | `public_html/depannage-marolles-en-brie/index.html` | /depannage-marolles-en-brie/ | `0126ad7c6533b77f435348e2e70c9e953028ef3ba042d45282ca84baeb595169` | `c3138609787a63ac39c5a6f11c0c57df16fd7549fdadde4370f10c4ce9263902` | `7b422d78f72726d2c76ca63a448ca3081dd3f7d9de83df3110cd843e3ba0e635` |
| 33 | `public_html/depannage-nogent-sur-marne/index.html` | /depannage-nogent-sur-marne/ | `d287b244bd54977240fada344e94fdaeb0cd1319b3856ed5d2c2524bf07907e6` | `ce5f52a7e32797373f7deef6ca2c35b940d233adc19b4b8efe90bcba993fde34` | `926afd69643ebbe5cab33f4eb7f4625ba78eeb8c983ff9a86a882390d9d508c0` |
| 34 | `public_html/depannage-noiseau/index.html` | /depannage-noiseau/ | `a56847eacd532b5d10eea6fdb4da57c38e4fca46a13843e13f3ff40d74434569` | `7200789dd6b04c9a635e606105a6542eb612101e784b8c0b4efcefb4724e68cc` | `8c0971a9254a6ff0a06b723a6bbbe324a5798ad86ccffc0a6161111ffc7d82f4` |
| 35 | `public_html/depannage-orly/index.html` | /depannage-orly/ | `c313a5888d655eab12624605606a4ad14d0fb3357548c4355dd3034b6fececd4` | `67883c9f465edcdaa5c83e16dc56677e0735ecdc0ab8283c04d1829869476b4d` | `b6935ff0a0625da58894de0b6e2d95ce7303df26a16e11a5600083e68c3d78f5` |
| 36 | `public_html/depannage-ormesson-sur-marne/index.html` | /depannage-ormesson-sur-marne/ | `d094a921aefe03eb8cfa23ba0e58e512dc691fb70633e98860b81f8ebe9c9d02` | `f944e83fe9b1d4fc2149b1ef5e558e3fcc957844296853d0033150afe4c48ee2` | `a17cd76f1d8630210a663985768b8dd8ba9aa7b31d62009b1d71ab4376a10022` |
| 37 | `public_html/depannage-perigny/index.html` | /depannage-perigny/ | `c486b876879b4c6a78bc5cc218cab21dbaa7d5b494d7867bf8b99845021f0fe2` | `d6355e33f29de8462074dfdc75cf9c0046f2507da0ce8d29d1592d7ddb4f0d60` | `5a0598f7fb051d8a3fe7e68674543b402b967870f9abb7bb20cbfa4c3e7d029c` |
| 38 | `public_html/depannage-rungis/index.html` | /depannage-rungis/ | `07403eac37ce6f8a56c866287c9c7089e6217b18a3981c0abe25a9d1bae41d57` | `4f7b4afe43d822c147abcdc35d1face9fc67f2c434a1f71b90f606d77eacdef2` | `e1c17e167a670b0b716d584316e14af8aef2d9e6adc02041a083853057a28303` |
| 39 | `public_html/depannage-saint-mande/index.html` | /depannage-saint-mande/ | `c0056e9e0c0cbba105761762d15c807ff5e72f15c2a5c3ac14ecef2be4d3c6ee` | `2260ecddd6d7de88f01b38504785bd1bd941beb7a06001802cbcdf84e0fa2c40` | `690166d4d23b395328901175acdc8c5ee0a005cf92933bf442a828b59fdd353d` |
| 40 | `public_html/depannage-saint-maur-des-fosses/index.html` | /depannage-saint-maur-des-fosses/ | `90f4958534403bf97156983065e53c107bbd4de67215550a9205cd00c8066461` | `565a8530bd9a3e8563e7789a9c569718e95f5c2f2387b9a65e64702fb6c2c1c5` | `42760214d8ad4e133a4a40069a12ddbd867b1ed98a6e2494ada4bd632f8cfe30` |
| 41 | `public_html/depannage-saint-maurice/index.html` | /depannage-saint-maurice/ | `7443ee5c14f8c76f2e122d5d6976a0dd96656d4d1971fdeb01473b1725207ea4` | `b02603a7b3a5bff15e68b935fa87f9a6509c63da5e7ef3a74d088f6dc71fc709` | `ae147243ff5015a72e12ceeb5ccbb4a0f8a049211b5f9635303fb6860dba7c7b` |
| 42 | `public_html/depannage-santeny/index.html` | /depannage-santeny/ | `dc31e23e81b37e93cf3d5a62be97228b4a3733f20d1305144842f911849d4b02` | `997511040d502fbcb53bc2cccbe9b168f0595e90f80497504d075100d8a89f0f` | `bae46cb764af6e04ddb9aa69643966e158f1941258095adb4442843f84202840` |
| 43 | `public_html/depannage-sucy-en-brie/index.html` | /depannage-sucy-en-brie/ | `698237a83288e511344b4d5d3838be9d9f50f146363478f586c83daf5fe8d964` | `ba80cb65011e108997c447cc73ecbb5afcbe311a70693bc72cb862675b01ffe6` | `14df6076a93c1b47eed632718f40aae94b16c16c80c6d322f8541348223d5162` |
| 44 | `public_html/depannage-thiais/index.html` | /depannage-thiais/ | `433f696a9d9222c96c66e4a614a98b59c70b6d393bd2f83cbfb7fe5de9c71449` | `21973a9ad61b467bbf0a4ac5b670ca4f85a92083ccf78a854800101f70739900` | `1ddf86a3d90f04c5cde0401e070ba55374a0a1e3d7512964cbc9207723ab57be` |
| 45 | `public_html/depannage-valenton/index.html` | /depannage-valenton/ | `879f15c24a4f3a3ad7eff7fb6efe8921acb939135246aaa86620eac9f53ef47a` | `159a06bb94a8c13c12c7409bc4b405ba02766ab3a23b802168af1f6f8eb5bebf` | `e6c19859c038106a8e7eb6c6c914edab16d8a9888d4c4c95c7e5d88a76e6e822` |
| 46 | `public_html/depannage-villecresnes/index.html` | /depannage-villecresnes/ | `362803f8b2646b3910f423e7ebb1f67f020235afd337ae5173dfafda86f647d6` | `3f57807c79a06738b77a7d00127474c5b50241436d7544827be7f9ab42c04f41` | `56a1aff9d7cc7be09d4f0bb15527a7842cb7bfb08547917b858eac72d5904c8c` |
| 47 | `public_html/depannage-villejuif/index.html` | /depannage-villejuif/ | `95c1fa3eef81872a998f52a784fee2f66e6bee590fa44153c190d2d64b7a7b8b` | `e6192341ca0c556bf183e0ee2b444a871139bce711ee608d82f022ef9ad9e4e0` | `ab559a658c38cd0aef293a40dd829eacca384493126406b787252527e3204fc7` |
| 48 | `public_html/depannage-villeneuve-le-roi/index.html` | /depannage-villeneuve-le-roi/ | `88f226397d9dbc8f4b1403c66af12b2ca9e69e397a37234779ed92ac58830799` | `11dd03ad28407fb17466e2b43ff9e382b49476382b1fa340b89361faa4798c14` | `4af7e25737175b4d0667546063b214b5d825e23d5175173b4a49dbb28b0f0430` |
| 49 | `public_html/depannage-villeneuve-saint-georges/index.html` | /depannage-villeneuve-saint-georges/ | `9caa17faa3317bf6e522cbc5faf83d0aef77222d172e21d91c6df65270744263` | `eeb8a9c5416989c059e5861e2dbfb48d6aeca5747f9ae8bcbbc6986025ef7c8d` | `48e316728ef4cc6f65a2b35bd9ed5b30b10c48dbfd4ecd30643d01229260cf50` |
| 50 | `public_html/depannage-villiers-sur-marne/index.html` | /depannage-villiers-sur-marne/ | `bf54f49e7d511176298cd9708f8e78eaaaa093965b53e35b8accff2f62c483e2` | `c0c0a18ac2ae8f2007dfc6679aab89a601f9c6f60881167d309bdb64699e8913` | `cd24b7371233c4b27750c4d337c6736ee85f8ad640b36620fc11eb4b172b9bed` |
| 51 | `public_html/depannage-vincennes/index.html` | /depannage-vincennes/ | `fdb80d75bff31d652c6db78e3a8455fa7739030b1a23b27fe766adf7cc337f6a` | `510dedc61e4351965164f5f97dca4fd83f98b2520fa9c9b0ad3e6a9833c86ef6` | `94b138dbb925dd1bde2285700f2e8662f935dcfe5035097eb23b64663f11afa1` |
| 52 | `public_html/depannage-vitry-sur-seine/index.html` | /depannage-vitry-sur-seine/ | `20cf5d8fe55db1aa3d14452f0f6783e5bfef22bcec41f22fac41cdae8eb70b6b` | `c4d1d9490ba758111bbe9a8a44825c815afcd14a92447bde07e05e5f8f6f1854` | `8c1a245d8e7d3648f7368b2d470d2b728f962e5ef1e6202d38067fae6f12da7e` |
| 53 | `public_html/faq/index.html` | /faq/ | `7582b8752ec8b41574d73b4e87fd7e97dd80301421f50d1b89db41c1c037e721` | `4fd3693fdd7ccdc490253b2d53a2835c78275155acf6254522a9e9ad662362df` | `129ef09331fe39adf76d0ccd8f89411b96209694b552d99551a47ff940824628` |
| 54 | `public_html/mentions-legales/index.html` | /mentions-legales/ | `bd2d8b2fb4ec4b25f7fbe517adb46e6df5da990717b44466523102b285003ea2` | `351b96311ceb8b2905f0b10719804b7fdd3a537621df6d6521e86c344762ea04` | `eb86a5b40e03776b87c3c95ff2a4f7cff6e789967c63ae076f80656c3a8179dd` |
| 55 | `public_html/panne-voiture/index.html` | /panne-voiture/ | `72103a3b04e656106822ff2cd6c8cc43a5cde393bdcec911bd4ca640ff9de18c` | `cc0bd785386e2eef1a29ede11d61711b3c47022c5fb9534e4a8ada7188a122a7` | `e1d43dacc37502c3bdee196a0d63005c10dbade793ee5e7b855a60bfde0e4708` |
| 56 | `public_html/plan-du-site/index.html` | /plan-du-site/ | `44280a16ab7721f4c8b14927ca069818ce102250882a388cb5b08c33c5092c74` | `6da4d55150172f24d24fed0d7d9106622b38a3369a7b01f6e9a5853ad748bd43` | `892f95c68b554cc4351a5386061e74f1aed48aa6128ac6510e3e14ce79398486` |
| 57 | `public_html/pneu-creve/index.html` | /pneu-creve/ | `e4039598bf7201762f2b9fe04925f50cf50504e28e62a91289872a0a92ffd7c9` | `f983487a4cf22b9a474976b52dc4fc7dea7b9e5f1e8d048b4157fe6280772b7c` | `db82dd6ff5f169609f757631ea7bed9c5159758aab78f39604d66f902d0599e3` |
| 58 | `public_html/remorquage/index.html` | /remorquage/ | `31d8821c4c34a1b0c4cd27145e34b9154d46f8ae053c8d3ae8d8d76028d5aab7` | `dc37ff6fac0ff2020331d9f32c4cb3a004c7e0836abb5d53c8065295290b49ab` | `cf1fea23aaace7abe2d809a48662a6fafe4944c64ccc30758f73a5374b074d8d` |
| 59 | `public_html/site.css` | /site.css | `9a60a531c42598cf711e4d796652d05a25be28754d2eb706731f5693ccdfaad5` | `bb3284c14c43d57d14dff7e536a21bf592c6dbf2954092eda9dc0bcc4487705d` | `bb3284c14c43d57d14dff7e536a21bf592c6dbf2954092eda9dc0bcc4487705d` |
| 60 | `public_html/site.js` | /site.js | `dcfd0b76cda0a521539f69b5de28a24a1dc77b928dbcc2e57bf7b33e3efb678a` | `7f16f52294160d0d5753a279e0d3d4c54126d03e3139b4d704a180f4d9eea807` | `7f16f52294160d0d5753a279e0d3d4c54126d03e3139b4d704a180f4d9eea807` |

## Contrôle après envoi (SHA servi = SHA attendu)

```bash
ok=0; ko=0
while read -r url attendu; do
  servi=$(curl -s -H "Cache-Control: no-cache" "https://vfdepannage.fr$url" | sha256sum | cut -d" " -f1)
  if [ "$servi" = "$attendu" ]; then ok=$((ok+1)); else ko=$((ko+1)); echo "ÉCART $url servi=$servi"; fi
  sleep 3   # la production renvoie 429 si on va trop vite
done <<'LISTE'
/ 9ae08a2430b90d9c6430fa120e5c7a3b0151fa51ba57c92d6e0c939898d6e29f
/404.html ef0c934a9966fc8fb6f5e9f321daa33d6bbae31cb7e73a9aa4c8dee809a404a8
/contact/ f49515aca18626def3fe515074281967a3418214e457370ef3e11d0e90e0ca6f
/depannage-94/ 99bdfbe508871fff3430827245804c6864339c5f912d3e843eed1f2ae46cbf29
/depannage-ablon-sur-seine/ b58c629c4d7becae3b93056d7105504c81a543a62ace5c81e2c5986397b8e1f1
/depannage-alfortville/ 49b2dac282316abf62e67976e466c9db7c62f68ee8f32ab435a10bde968c99b4
/depannage-arcueil/ 9302a254b62392d03e5aec395522ed5e57ac20168e85eb0bf9442d92db44d4f2
/depannage-batterie/ c4b0778250b1773843f1a850426255519af43c65104d1995981a31b0f65b4f6b
/depannage-boissy-saint-leger/ 685a868b81a53fe195ce6a845eb7ccccbcf98508b0f728c5fca44c94fe3c2407
/depannage-bonneuil-sur-marne/ 4566ec73a184a3ff7a97d2971c5691a7d622a5b4ffd41139b49f056ffc069249
/depannage-bry-sur-marne/ ad8c2f01d3db6e326fc6d9dfa8c03be1e01542f0a6f92fd14b76cdd8f180ced2
/depannage-cachan/ c7288b2ebe6e2c9ecfd7442f0a7769d20b9b5ed72193b9a5262e0f8172868d76
/depannage-champigny-sur-marne/ 8b680fa56afbdc0ce7b3a2b9933243efe9fa49346f56953a88d31cb6b96ec701
/depannage-charenton-le-pont/ bfc2e2e61c04d7e4456dab0d4063ba6332a8a4d3bd10023564b39eaed602a7a7
/depannage-chennevieres-sur-marne/ 35fe26d89c5b6c76c5ded33cce5b7a91f341ea0254d0af8cb8cc7dfe9e37746d
/depannage-chevilly-larue/ e5a6f627065eb1c61ea9ec85abbdffca3098e99e5c1d97a24d6527f15afe6ada
/depannage-choisy-le-roi/ c68fa523522a2a299cd5c0bb6fdcb97d37d787a270cfd48332d031cee1d34fe3
/depannage-creteil/ 8ab7f3218c3a825991097278df7d0e691fd7810b71bb990945270e2495cfe26c
/depannage-fontenay-sous-bois/ 9408e352e10af130b408c7175666ec2355540a62635f498eca9f673c88821b4f
/depannage-fresnes/ d1b784d71dcd43ac3d6f5dd1a036b06c3a0c31268e46218eebc2dd0e9401230a
/depannage-gentilly/ 406cc3821fa505d443b783a214abd33be3a3026464fe30bf6655b65351b044d8
/depannage-ivry-sur-seine/ e4aa60bc8434b48371d7fa69b5355832e8e1ec8b8988d1ae322a09f18b564593
/depannage-joinville-le-pont/ 2a2f6ed4f03fbb9001ce9f700e74e4701a4f118fe16ce5cd20473b25964712a1
/depannage-la-queue-en-brie/ 6f57382d0994bb4c7e92cd1c372c15bfb6a28da1ec8b41cd90825b7635361f31
/depannage-le-kremlin-bicetre/ 625fe0baef28e9a032e9a5e7a1b6120f29c5b2cc18a2001220e51d9ec197f921
/depannage-le-perreux-sur-marne/ 21276c4a9d88afaf475fba8c35cde99832fb397e2cb60b6f5229f07571da288c
/depannage-le-plessis-trevise/ a3d589c07ffb2dc7c56449d4a25d4ebd4967879f63f12f91543bf2d892fac6b2
/depannage-lhay-les-roses/ b4666b4d55edaeafb2aa6e2c3363be058ce94a113457b73f78e4c338a88fa7a6
/depannage-limeil-brevannes/ a3293a548073e74a3f1a420e0efc590985020f64ca163f4d61ef617873e269e3
/depannage-maisons-alfort/ ade144deca0684c6b43e7577f13b9029a94761e15098b26987f475e520f9a818
/depannage-mandres-les-roses/ a44209d0d90ee3ad90ea41a3b4dc4f537b9a20f9676c79e03eba013b812a3eb1
/depannage-marolles-en-brie/ 0126ad7c6533b77f435348e2e70c9e953028ef3ba042d45282ca84baeb595169
/depannage-nogent-sur-marne/ d287b244bd54977240fada344e94fdaeb0cd1319b3856ed5d2c2524bf07907e6
/depannage-noiseau/ a56847eacd532b5d10eea6fdb4da57c38e4fca46a13843e13f3ff40d74434569
/depannage-orly/ c313a5888d655eab12624605606a4ad14d0fb3357548c4355dd3034b6fececd4
/depannage-ormesson-sur-marne/ d094a921aefe03eb8cfa23ba0e58e512dc691fb70633e98860b81f8ebe9c9d02
/depannage-perigny/ c486b876879b4c6a78bc5cc218cab21dbaa7d5b494d7867bf8b99845021f0fe2
/depannage-rungis/ 07403eac37ce6f8a56c866287c9c7089e6217b18a3981c0abe25a9d1bae41d57
/depannage-saint-mande/ c0056e9e0c0cbba105761762d15c807ff5e72f15c2a5c3ac14ecef2be4d3c6ee
/depannage-saint-maur-des-fosses/ 90f4958534403bf97156983065e53c107bbd4de67215550a9205cd00c8066461
/depannage-saint-maurice/ 7443ee5c14f8c76f2e122d5d6976a0dd96656d4d1971fdeb01473b1725207ea4
/depannage-santeny/ dc31e23e81b37e93cf3d5a62be97228b4a3733f20d1305144842f911849d4b02
/depannage-sucy-en-brie/ 698237a83288e511344b4d5d3838be9d9f50f146363478f586c83daf5fe8d964
/depannage-thiais/ 433f696a9d9222c96c66e4a614a98b59c70b6d393bd2f83cbfb7fe5de9c71449
/depannage-valenton/ 879f15c24a4f3a3ad7eff7fb6efe8921acb939135246aaa86620eac9f53ef47a
/depannage-villecresnes/ 362803f8b2646b3910f423e7ebb1f67f020235afd337ae5173dfafda86f647d6
/depannage-villejuif/ 95c1fa3eef81872a998f52a784fee2f66e6bee590fa44153c190d2d64b7a7b8b
/depannage-villeneuve-le-roi/ 88f226397d9dbc8f4b1403c66af12b2ca9e69e397a37234779ed92ac58830799
/depannage-villeneuve-saint-georges/ 9caa17faa3317bf6e522cbc5faf83d0aef77222d172e21d91c6df65270744263
/depannage-villiers-sur-marne/ bf54f49e7d511176298cd9708f8e78eaaaa093965b53e35b8accff2f62c483e2
/depannage-vincennes/ fdb80d75bff31d652c6db78e3a8455fa7739030b1a23b27fe766adf7cc337f6a
/depannage-vitry-sur-seine/ 20cf5d8fe55db1aa3d14452f0f6783e5bfef22bcec41f22fac41cdae8eb70b6b
/faq/ 7582b8752ec8b41574d73b4e87fd7e97dd80301421f50d1b89db41c1c037e721
/mentions-legales/ bd2d8b2fb4ec4b25f7fbe517adb46e6df5da990717b44466523102b285003ea2
/panne-voiture/ 72103a3b04e656106822ff2cd6c8cc43a5cde393bdcec911bd4ca640ff9de18c
/plan-du-site/ 44280a16ab7721f4c8b14927ca069818ce102250882a388cb5b08c33c5092c74
/pneu-creve/ e4039598bf7201762f2b9fe04925f50cf50504e28e62a91289872a0a92ffd7c9
/remorquage/ 31d8821c4c34a1b0c4cd27145e34b9154d46f8ae053c8d3ae8d8d76028d5aab7
/site.css 9a60a531c42598cf711e4d796652d05a25be28754d2eb706731f5693ccdfaad5
/site.js dcfd0b76cda0a521539f69b5de28a24a1dc77b928dbcc2e57bf7b33e3efb678a
LISTE
echo "conformes : $ok, écarts : $ko"
```
