# -*- coding: utf-8 -*-
"""All catalog data and manual text for the DL47s 1.12.2 mod set (used by the web page and the PDF)."""

RP = '/home/claude/rp12/out/assets/dl47sredpower/textures/'
FA = '/home/claude/fa12/out/assets/dl47sfarmers/textures/'
MISC = '/home/claude/art/misc/'

# vanilla ingredient names
V = dict(glass='ガラス', redstone='レッドストーン', daylight='日照センサー', iron='鉄インゴット', goldblock='金ブロック',
         gold='金インゴット', diablock='ダイヤモンドブロック', dia='ダイヤモンド', rsblock='レッドストーンブロック',
         wool='羊毛（色は自由）', ironblock='鉄ブロック', obsidian='黒曜石', bucket='バケツ', sapling='苗木（種類は自由）',
         furnace='かまど', piston='ピストン', anvil='金床', dirt='土', clock='時計', lapis='ラピスラズリ', emerald='エメラルド',
         blaze='ブレイズパウダー', spider='発酵したクモの目', rod='ブレイズロッド', magma='マグマクリーム', star='ネザースター',
         minecart='トロッコ', hoe='鉄のクワ', chest='チェスト', dispenser='ディスペンサー', sword='鉄の剣', bonemeal='骨粉',
         flesh='腐った肉', pumpkin='カボチャ', stick='棒', hay='干草の俵', planks='木材（種類は自由）', cauldron='大釜',
         hopper='ホッパー', milk='牛乳入りバケツ', water='水入りバケツ', bottle='ガラス瓶', bread='パン', wheat='小麦',
         bowl='ボウル', shears='ハサミ', workbench='作業台', fish='生のタラ／生の鮭')

MODS = [
    dict(id='redpower', name='DL47s RedPower', version='2.7.1', icon='rp:items/rf_sword', color='#d8322e',
         short='発電・蓄電・機械・RF装備をまとめたエネルギーMOD',
         need='サーバーと全員', jar='dl47sredpower.jar',
         body='ソーラーパネルや風力・地熱・バイオ・牛乳の発電機で電気を作り、RFタンクにためて、粉砕・修理・植物の培養・充電をする機械を動かします。'
              'RFで動く剣・銃・ライフル・レールガン・アサルトライフル・ランス・ジェットパック・シールドと、レベルとチップで強化できるRFアーマーも入っています。電気はForge Energy（RF/FE）なので、Mekanism などのケーブルや機械とそのままつながります。'),
    dict(id='farmers', name='DL47s Farmers', version='1.1.0', icon='fa:items/tractor', color='#4fa83a',
         short='トラクターと農業・畜産・料理を広げるMOD',
         need='サーバーと全員', jar='dl47sfarmers.jar',
         body='乗って走るだけで畑を耕し、種をまき、収穫し、肥料をまくトラクター。スプリンクラー・かかし・自動給餌機・屠殺機・サイロ・バイオ燃料の精製機と給油スタンド。'
              '米・トマト・トウモロコシ・大豆・イチゴの5つの作物と、ご飯・寿司・味噌汁・ピザなどの料理が加わります。'),
    dict(id='anchorpoints', name='Anchor Points', version='1.3.0', icon='misc:anchorpoints', color='#4a86e8',
         short='好きな場所に名前を付けて保存し、方向と距離を表示するMOD',
         need='サーバーと使う人', jar='anchorpoints.jar',
         body='Bキーで一覧を開き、今いる場所に名前とアイコンを付けて登録します。自分だけのものと全員共通のものを作れ、並べ替え・絞り込みができます。'
              '選んだ地点への方向と距離を画面に出す追跡表示つき（同じディメンションのみ）。OPかクリエイティブなら、別のディメンションの地点へもテレポートできます。'
              'よく使う地点は★でお気に入りにして絞り込んだり、ピン留めで一覧のいちばん上に固定したりできます（どちらも自分のPCに保存）。登録済みの地点は、編集画面から今いる場所へ移し替えられます。'),
    dict(id='megastacks', name='Mega Stacks', version='1.0.4', icon='misc:megastacks', color='#b8803c',
         short='1スタックの最大数を増やすMOD（初期値1280）',
         need='サーバーと全員', jar='megastacks.jar',
         body='64個まで重なるアイテムは1280個まで（初期値）重なるようになります。16個までの物はその1/4、1個しか持てない物は1個のまま。'
              'チェストやかまど、他MODのインベントリの上限も合わせて広がります。OPは /megastacks <数> で変更でき、接続中の全員に反映されます。'),
    dict(id='guiscaleplus', name='GUI Scale Plus', version='1.0.1', icon='misc:guiscaleplus', color='#6a6ad8',
         short='GUIの大きさを3.25倍などの小数で設定できるようにするMOD',
         need='使う人だけ（クライアント専用）', jar='guiscaleplus.jar',
         body='ビデオ設定の「GUIの大きさ」ボタンを押すと入力画面が開き、×3.25 のように数値で入力したり、±0.05〜0.5 のボタンで細かく変えたりできます。'
              '高解像度の画面（Retina のMacなど）で「×3だと小さい、×4だと大きい」ときに使います。'),
    dict(id='playerlocator', name='Player Locator', version='1.0.0', icon='misc:playerlocator', color='#c9a050',
         short='ほかのプレイヤーの方向・距離・高さを画面右上に出すMOD',
         need='サーバーと全員', jar='playerlocator.jar',
         body='マルチで一緒に遊んでいる人が、どちらの方向に何ブロック先にいるか、自分より上か下か、別のディメンションにいるかを、画面右上に一覧表示します。'
              'アイテムも燃料も要りません。Lキーで表示のオン・オフを切り替えます。'),
]

# ---------------------------------------------------------------------------------------------
# items. kind: block / item / gear / food / crop / feature.  recipe: shaped rows+key | shapeless list | smelt
def S(rows, key, count=1):
    return dict(type='shaped', rows=rows, key=key, count=count)


def L(items, count=1):
    return dict(type='shapeless', items=items, count=count)


def F(src):
    return dict(type='smelt', items=[src])


ITEMS = []


def add(mod, id, name, cat, icon, desc, stats=None, recipe=None, tags='', how=None):
    ITEMS.append(dict(mod=mod, id=id, name=name, cat=cat, icon=icon, desc=desc, stats=stats or [], recipe=recipe, tags=tags, how=how or []))


# ============================== RedPower
I_, R_ = ('iron',), ('redstone',)
add('redpower', 'solar_panel_basic', 'ソーラーパネル', '発電', 'iso:solar_panel_basic',
    '空が見えている昼間に発電し、隣のブロックへ自動で送電します。雨や雷雨のときは出力が半分。夜・ネザー・エンドでは止まります。右クリックで発電量か止まっている理由を表示。',
    [('昼間の出力', '20 RF/t'), ('内部バッファ', '4,000 RF')],
    S(['GGG', 'RDR', 'III'], dict(G='glass', R='redstone', D='daylight', I='iron')), 'solar 太陽')
add('redpower', 'solar_panel_advanced', '上級ソーラーパネル', '発電', 'iso:solar_panel_advanced',
    'ソーラーパネル4枚分を1ブロックにまとめたもの。条件はソーラーパネルと同じです。',
    [('昼間の出力', '80 RF/t'), ('内部バッファ', '16,000 RF')],
    S(['gSg', 'SBS', 'gSg'], dict(S='@solar_panel_basic', B='goldblock', g='gold')), 'solar 太陽')
add('redpower', 'solar_panel_ultimate', '究極ソーラーパネル', '発電', 'iso:solar_panel_ultimate',
    '上級ソーラーパネル4枚分。昼間だけで1日中動く機械をまかなえる出力です。',
    [('昼間の出力', '320 RF/t'), ('内部バッファ', '64,000 RF')],
    S(['dSd', 'SBS', 'dSd'], dict(S='@solar_panel_advanced', B='diablock', d='dia')), 'solar 太陽')
add('redpower', 'rf_tank_small', 'RFタンク（小）', '蓄電', 'iso:rf_tank_small',
    '電気をためるブロック。GUIで6面それぞれを「入力・出力・無効」に設定できます（初期は全面入力）。壊しても蓄電量は残ります。出力面から隣の機械やタンクへ自動で送ります。',
    [('容量', '250,000 RF'), ('入出力の上限', '各 250 RF/t')],
    S(['IRI', 'RCR', 'IRI'], dict(I='iron', R='redstone', C='rsblock')), 'battery バッテリー 蓄電池')
add('redpower', 'rf_tank_medium', 'RFタンク（中）', '蓄電', 'iso:rf_tank_medium',
    'RFタンク（小）の4倍の容量と入出力。使い方は同じです。',
    [('容量', '1,000,000 RF'), ('入出力の上限', '各 1,000 RF/t')],
    S(['GRG', 'TCT', 'GRG'], dict(G='gold', R='redstone', C='rsblock', T='@rf_tank_small')), 'battery バッテリー')
add('redpower', 'rf_tank_large', 'RFタンク（大）', '蓄電', 'iso:rf_tank_large',
    'いちばん大きいタンク。大きな発電所のまとめ役に。',
    [('容量', '4,000,000 RF'), ('入出力の上限', '各 4,000 RF/t')],
    S(['DRD', 'TCT', 'DRD'], dict(D='dia', R='redstone', C='rsblock', T='@rf_tank_medium')), 'battery バッテリー')
add('redpower', 'generator_wind', '風力発電機', '発電', 'iso:generator_wind',
    '高い所ほど、周りが開けているほど発電します。Y64以下では動かず、Y96で50%、Y128以上で100%。周囲7×7×5の空気の割合が「開け具合」。雨で1.25倍、雷雨で1.5倍。昼夜は関係ありません。',
    [('最大出力', '32 RF/t（雷雨で48）'), ('内部バッファ', '10,000 RF'), ('アップグレード', 'スピードのみ（+25%／個）')],
    S(['IWI', 'WCW', 'IRI'], dict(I='iron', W='wool', C='ironblock', R='redstone')), 'wind 風車')
add('redpower', 'generator_geothermal', '地熱発電機', '発電', 'iso:generator_geothermal',
    '6面のうち、隣にある溶岩源の数×8 RF/t を発電します。溶岩は減りません。流れている溶岩は数えません。ネザーでも使えます。',
    [('出力', '溶岩源1つにつき 8 RF/t（最大48）'), ('内部バッファ', '20,000 RF'), ('アップグレード', 'スピードのみ')],
    S(['IOI', 'OBO', 'IRI'], dict(I='iron', O='obsidian', B='bucket', R='redstone')), 'geothermal lava 溶岩')
add('redpower', 'generator_bio', 'バイオ発電機', '発電', 'iso:generator_bio',
    '植物やモブの落とし物を燃やして発電します。葉・草は480 RF、種は640 RF、作物・リンゴ・キノコ・腐った肉などは1,280 RF、苗木は1,600 RF、カボチャ3,200 RF、スイカ5,120 RF、干草の俵9,600 RF。他MODの苗木・種・葉・作物（鉱石辞書）にも対応。ホッパーで燃料を入れられます。',
    [('出力', '16 RF/t'), ('内部バッファ', '20,000 RF'), ('アップグレード', 'スピード・コスト')],
    S(['ISI', 'SFS', 'IRI'], dict(I='iron', S='sapling', F='furnace', R='redstone')), 'bio biomass')
add('redpower', 'generator_milk', '牛乳発電機', '発電', 'iso:generator_milk',
    '牛乳を2 mB/t使って発電します。バケツ1杯で20,000 RF（25秒）。GUIの上の枠に牛乳バケツや液体容器を入れると中身が移り、空き容器は下の枠に出ます。液体パイプで直接流し込むこともできます。他MODの「milk」液体も使えます。',
    [('出力', '40 RF/t'), ('牛乳の消費', '2 mB/t'), ('内部タンク', '8,000 mB'), ('内部バッファ', '40,000 RF')],
    S(['IGI', 'BFB', 'IRI'], dict(I='iron', G='glass', B='bucket', F='furnace', R='redstone')), 'milk 牛乳')
add('redpower', 'upgrade_speed', 'スピードアップグレード', '部品', 'rp:items/upgrade_speed',
    '発電機を右クリックして装着（最大4個）。バイオ・牛乳は出力+50%（燃料も同じだけ速く減る）、風力・地熱は出力+25%。スニーク＋素手の右クリックで全部外せます。',
    [('効果', 'バイオ・牛乳 +50%／風力・地熱 +25%（1個あたり）')],
    S(['GRG', 'RCR', 'GRG'], dict(G='gold', R='redstone', C='clock')), 'upgrade 強化')
add('redpower', 'upgrade_cost', 'コストアップグレード', '部品', 'rp:items/upgrade_cost',
    'バイオ・牛乳発電機専用。燃料1つあたりの発電量が+25%になります（最大4個）。',
    [('効果', '燃料あたりの発電量 +25%（1個あたり）')],
    S(['LRL', 'RER', 'LRL'], dict(L='lapis', R='redstone', E='emerald')), 'upgrade 燃費')
add('redpower', 'crusher', '粉砕ブロック', '機械', 'iso:crusher',
    '入力9枠のブロックを、道具3枠のツルハシ・シャベル・斧で壊し、ドロップを出力12枠に出します。幸運・シルクタッチ・耐久力が効き、道具は耐久が残り1で止まるので壊れません。鉱石の経験値は機械にたまり、GUIで受け取れます。',
    [('消費', 'ブロック1個につき 20 RF'), ('速さ', '最大 8個/tick'), ('蓄電', '100,000 RF（入力 2,000 RF/t まで）')],
    S(['IPI', 'PBP', 'IRI'], dict(I='iron', P='piston', B='ironblock', R='redstone')), 'crusher 採掘')
add('redpower', 'repairer', '修理台', '機械', 'iso:repairer',
    '9枠に入れた道具・防具の耐久を、RFを使って一気に直します。RFを受け取れるアイテム（RF装備や他MODの物）の充電もします。パイプで取り出せるのは修理・充電が終わった物だけです。',
    [('消費', '耐久1につき 50 RF'), ('蓄電', '100,000 RF（入力 1,000 RF/t まで）')],
    S(['IAI', 'GBG', 'IRI'], dict(I='iron', A='anvil', G='gold', B='rsblock', R='redstone')), 'repair 修理')
add('redpower', 'incubator', '植物培養器', '機械', 'iso:incubator',
    '種の枠（9枠）の種・苗木・サトウキビなどを、土も水もなしにRFで育て、作物の枠（24枠）に収穫物を出します。120 tickごとに種1個あたり設定した量のRFを配り、1 RFで成長60 tick分。1回の収穫に成長6,000 tick（＝種1個あたり100 RF）が必要です。他MODの植物にも対応。',
    [('収穫に必要', '種1個あたり 100 RF'), ('蓄電', '10,000,000 RF（入力 100,000 RF/t まで）')],
    S(['GGG', 'SDS', 'IRI'], dict(G='glass', S='sapling', D='dirt', I='iron', R='redstone')), 'incubator 栽培')
add('redpower', 'mod_table', '改造台', '機械', 'iso:mod_table',
    'RF装備・RFアーマー（ジェットパック、ジェット内蔵の胸当ても）のチップを自由に付け外しできる台。1列が「装備1つ＋チップ4マス」で、6列あるので6個の装備を同時に編集できます。左のマスに装備を置くと、右の4マスにその装備のチップが並びます。チップをドラッグで入れれば取り付け、取り出せば取り外し。シフトクリックでチップを入れると、付けられる最初の装備に付きます。電気はいりません。壊すと中の装備は落ちます。',
    [('列', '6（装備1＋チップ4）'), ('電気', '不要')],
    S(['GDG', 'RWR', 'III'], dict(G='gold', D='dia', R='redstone', W='workbench', I='iron')), 'mod table modification 改造 チップ')
add('redpower', 'charger', 'RFチャージャー', '機械', 'iso:charger',
    '4枠に入れたアイテムを充電します。他MODのRF/FEアイテムも充電できます。パイプで取り出せるのは満充電の物だけです。',
    [('充電速度', '1枠あたり最大 5,000 RF/t'), ('蓄電', '1,000,000 RF（入力 20,000 RF/t まで）')],
    S(['IRI', 'TBT', 'IRI'], dict(I='iron', R='redstone', T='@rf_tank_small', B='rsblock')), 'charger 充電')
add('redpower', 'rf_sword', 'RFソード', 'RF装備', 'rp:items/rf_sword',
    '攻撃するたびにRFを使う剣。耐久はなく壊れません。スニーク＋右クリックでモード（弱・通常・強）を切り替え。RFが切れるとダメージ2になります。',
    [('ダメージ', '弱6／通常8／強10'), ('1回のRF', '20／100／400'), ('容量', '100,000 RF')],
    S([' D ', 'GDG', ' T '], dict(D='dia', G='gold', T='@rf_tank_small')), 'sword 武器')
add('redpower', 'rf_gun', 'RFガン', 'RF装備', 'rp:items/rf_gun',
    '右クリックで赤いエネルギー弾を撃ちます。弾はまっすぐ速く飛び（重力なし）、当たると燃焼・麻痺チップの効果も出ます。次に撃てるまで0.5秒。',
    [('ダメージ', '弱5／通常7／強10'), ('1発のRF', '50／200／800'), ('射程', '約49ブロック'), ('容量', '200,000 RF')],
    S(['IIR', 'DTG', 'I  '], dict(I='iron', R='redstone', D='dia', T='@rf_tank_small', G='gold')), 'gun 銃 武器')
add('redpower', 'rf_rifle', 'RFライフル', 'RF装備', 'rp:items/rf_rifle',
    '右クリックで1発ずつ撃つ、威力と射程の長い銃。Zキーを押している間スコープでズームします（操作設定で変更可）。スニーク＋右クリックでモード（弱・通常・強）を切り替え。',
    [('ダメージ', '弱12／通常16／強22'), ('1発のRF', '150／500／1500'), ('射程', '約96ブロック'), ('連射間隔', '1.5秒'), ('容量', '300,000 RF')],
    S(['LII', 'IXD', 'I  '], dict(L='glass', I='iron', X='@rf_gun', D='dia')), 'rifle sniper スナイパー 銃 武器')
add('redpower', 'rf_railgun', 'RFレールガン', 'RF装備', 'rp:items/rf_railgun',
    '右クリック長押しで構えてチャージし、離すと一瞬で届くビームを撃ちます。並んだ敵をまとめて貫通します（ブロックで止まる）。構えるのに1秒（それまでは撃てない）、2.5秒で最大チャージ。構えている間は向きを変えられるだけで、移動・ジャンプはできません。ダメージとRFはチャージ量に比例（構え完了時は4割）。次に撃てるまで2秒。',
    [('最大ダメージ', '弱25／通常35／強50'), ('最大チャージのRF', '600／2000／6000'), ('射程', '64ブロック（貫通）'), ('容量', '500,000 RF')],
    S(['GGD', 'BXT', 'G  '], dict(G='gold', D='dia', B='rsblock', X='@rf_rifle', T='@rf_tank_medium')), 'railgun レールガン 貫通 武器')
add('redpower', 'rf_assault_rifle', 'RFアサルトライフル', 'RF装備', 'rp:items/rf_assault_rifle',
    '右クリック長押しで連射します（1秒に約6発、少しばらける）。1発は弱いですが、敵の無敵時間を無視して全弾当たります。',
    [('1発のダメージ', '弱3／通常4／強6'), ('1発のRF', '20／60／200'), ('射程', '約48ブロック'), ('容量', '300,000 RF')],
    S(['IIB', 'IXI', 'G  '], dict(I='iron', B='rsblock', X='@rf_gun', G='gold')), 'assault rifle 連射 銃 武器')
add('redpower', 'rf_lance', 'RFランス', 'RF装備', 'rp:items/rf_lance',
    '左クリックで前に突きながら移動し、通り道の敵にまとめて当たります。ダッシュ中に突くと、ダメージ1.5倍・移動距離もアップ（約5マス→約8マス）。次に突けるまで1秒。普通に殴っても武器として使えます。',
    [('突きのダメージ', '弱7／通常10／強14（ダッシュで1.5倍）'), ('1回のRF', '100／300／900'), ('容量', '200,000 RF')],
    S(['  D', ' DG', 'TG '], dict(D='dia', G='gold', T='@rf_tank_small')), 'lance ランス 槍 突進 武器')
add('redpower', 'rf_jetpack', 'RFジェットパック', 'RF装備', 'rp:items/rf_jetpack',
    '胴に装備し、ジャンプキーを押し続けると上昇します。噴射している間は落下ダメージを受けません。ただし噴射をやめてから落ちた分は、普通に落下ダメージを受けます（高い所でキーを離すと危険。少しずつ噴射しながら降りれば安全です）。RFアーマー強化キットでLv3まで強化でき、同じLvのRF胸当てに組み込めます（胸当てを右手、ジェットパックを左手に持ってスニーク＋右クリック）。',
    [('上昇の速さ', 'Lv1 ×1.0／Lv2 ×1.3／Lv3 ×1.7'), ('消費（上昇中）', 'Lv1 40／Lv2 30／Lv3 20 RF/t'), ('容量', 'Lv1 50万／Lv2 75万／Lv3 100万 RF'), ('強化', 'RFアーマー強化キットLv2・Lv3'), ('組み込み', '同じLvのRF胸当てに')],
    S(['ITI', 'RIR', 'G G'], dict(I='iron', T='@rf_tank_small', R='redstone', G='gold')), 'jetpack 飛行')
add('redpower', 'energy_shield', 'エネルギーシールド', 'RF装備', 'rp:items/energy_shield',
    'インベントリに入れておくだけで、受けるダメージの40%をRFで肩代わりします。防御チップ1個につき+10%（2個まで、最大60%）。',
    [('軽減率', '40%（チップで最大60%）'), ('消費', 'ダメージ1につき 100 RF'), ('容量', '200,000 RF')],
    S(['IDI', 'DTD', 'IDI'], dict(I='iron', D='dia', T='@rf_tank_small')), 'shield 盾')
ARMOR_NOTE = 'RFが切れても鉄の防具相当の防御は残ります（機能は止まる）。ダメージを受けるとRFを使います。手に持ってスニーク＋右クリックで機能のON/OFF、左手に強化キットやチップを持っていれば強化・取り付け。'
add('redpower', 'rf_helmet', 'RFヘルメット', 'RFアーマー', 'rp:items/rf_helmet',
    '暗視（Nキーで切替）と水中呼吸（水中で息が減らない）。' + ARMOR_NOTE,
    [('防御', 'Lv1 3／Lv2 4／Lv3 4'), ('暗視', '2 RF/t'), ('水中呼吸', '10 RF/t（水中のみ）'), ('容量', 'Lv1 30万／Lv2 45万／Lv3 60万 RF')],
    S(['DRD', 'DTD'], dict(D='dia', R='redstone', T='@rf_tank_small')), 'armor helmet 防具 暗視')
add('redpower', 'rf_chestplate', 'RF胸当て', 'RFアーマー', 'rp:items/rf_chestplate',
    'いちばん防御が高い部位。ノックバック耐性つき。耐火チップを付けると炎・溶岩のダメージを受けなくなります。同じLvのRFジェットパックを組み込むと「RF胸当て＋ジェット」になり、防具のままジェットで飛べます（スニーク＋右クリックでジェットのON/OFF。組み込んだジェットは外せません。強化キットで胸当てとジェットが一緒に上がります）。' + ARMOR_NOTE,
    [('防御', 'Lv1 8／Lv2 9／Lv3 10'), ('ノックバック耐性', 'Lv1 +15%／Lv2 +30%／Lv3 +45%'), ('容量', 'Lv1 30万／Lv2 45万／Lv3 60万 RF'), ('ジェット内蔵時の容量', 'Lv1 80万／Lv2 120万／Lv3 160万 RF')],
    S(['D D', 'DTD', 'DRD'], dict(D='dia', R='redstone', T='@rf_tank_small')), 'armor chestplate 防具')
add('redpower', 'rf_leggings', 'RFレギンス', 'RFアーマー', 'rp:items/rf_leggings',
    '移動速度アップ（Vキーで切替）。歩いている間だけRFを使います。' + ARMOR_NOTE,
    [('防御', 'Lv1 6／Lv2 7／Lv3 8'), ('移動速度', 'Lv1 +20%／Lv2 +35%／Lv3 +50%'), ('容量', 'Lv1 30万／Lv2 45万／Lv3 60万 RF')],
    S(['DTD', 'R R', 'D D'], dict(D='dia', R='redstone', T='@rf_tank_small')), 'armor leggings 防具 速度')
add('redpower', 'rf_boots', 'RFブーツ', 'RFアーマー', 'rp:items/rf_boots',
    '落下ダメージ軽減とジャンプ強化。地上で後ろキー（S）を素早く2回押すとバックステップで後ろへ跳びます（次まで Lv1 1秒／Lv2 0.75秒／Lv3 0.5秒）。落下ダメージ軽減はON/OFFに関係なく常に効き、Lv3は落下ダメージを完全に防ぎます（RFが残っている間だけ。3ブロックを超えた1ブロックごとに40 RF）。Lv2以上では1マスの段差を歩いてのぼれます（スニーク中は無効）。' + ARMOR_NOTE,
    [('防御', 'Lv1 3／Lv2 3／Lv3 4'), ('落下ダメージ', 'Lv1 半分／Lv2 1/4／Lv3 ゼロ'), ('段差のぼり', 'Lv2・Lv3 で1マス'), ('バックステップ', 'Lv1 約3マス／Lv2 約4マス／Lv3 約5マス（1回200 RF）'), ('容量', 'Lv1 30万／Lv2 45万／Lv3 60万 RF')],
    S(['R R', 'DTD'], dict(D='dia', R='redstone', T='@rf_tank_small')), 'armor boots 防具 ジャンプ')
add('redpower', 'rf_armor_kit_2', 'RFアーマー強化キットLv2', 'RFアーマー', 'rp:items/rf_armor_kit_2',
    'RFアーマー1部位、またはRFジェットパックを Lv1 → Lv2 にします。装備を右手、キットを左手に持ってスニーク＋右クリック。防御・強靭さ・最大RF・機能の強さが上がります。',
    [('対象', 'Lv1 の RFアーマー・RFジェットパック')],
    S(['GDG', 'DBD', 'GDG'], dict(G='gold', D='dia', B='rsblock')), 'upgrade kit 強化')
add('redpower', 'rf_armor_kit_3', 'RFアーマー強化キットLv3', 'RFアーマー', 'rp:items/rf_armor_kit_3',
    'RFアーマー1部位、またはRFジェットパックを Lv2 → Lv3 にします。使い方はLv2キットと同じ。',
    [('対象', 'Lv2 の RFアーマー・RFジェットパック')],
    S(['DED', 'EKE', 'DND'], dict(D='dia', E='emerald', N='star', K='@rf_armor_kit_2')), 'upgrade kit 強化')
add('redpower', 'chip_remover', 'チップリムーバー', 'RF装備', 'rp:items/chip_remover',
    'RF装備・RFアーマー（ジェット内蔵の胸当ても）に付いたチップを全部外して、チップとして返します。何度でも使えます。装備を右手、これを左手に持ってスニーク＋右クリック。容量チップを外すと、新しい最大RFを超えた分のRFはなくなります。',
    [('外せる数', '付いているチップ全部'), ('耐久', 'なし（何度でも使える）')],
    S([' R ', 'GSG', ' I '], dict(R='redstone', G='gold', S='shears', I='iron')), 'chip remover チップ 外す')
CHIP_HOW = '装備を右手、チップを左手に持ってスニーク＋右クリックで取り付け（1つの装備に最大4個）。外すときはチップリムーバーを使います。'
for cid, name, center, eff, tag in (
        ('chip_fire', '火炎チップ', 'blaze', 'RF武器（剣・銃・ランス）：当てた敵を燃やす（1個まで）', 'fire'),
        ('chip_stun', '麻痺チップ', 'spider', 'RF武器（剣・銃・ランス）：当てた敵を3秒しびれさせる（移動速度低下・弱体化、1個まで）', 'stun'),
        ('chip_power', '出力チップ', 'rod', 'RF武器（剣・銃・ランス）：ダメージ+1（2個まで）', 'power'),
        ('chip_efficiency', '効率チップ', 'emerald', 'すべてのRF装備・アーマー：消費RF-20%（2個まで）', 'efficiency'),
        ('chip_capacity', '容量チップ', 'rsblock', 'すべてのRF装備・アーマー：最大RF+100%（2個まで）', 'capacity'),
        ('chip_defense', '防御チップ', 'obsidian', 'エネルギーシールド：軽減率+10%／RFアーマー：防御+1（2個まで）', 'defense'),
        ('chip_fireproof', '耐火チップ', 'magma', 'RF胸当て：炎・溶岩のダメージを受けない（RFを消費、1個まで）', 'fireproof')):
    add('redpower', cid, name, 'チップ', 'rp:items/' + cid, eff + '。' + CHIP_HOW, [('効果', eff)],
        S(['GRG', 'RXR', 'GRG'], dict(G='gold', R='redstone', X=center)), 'chip ' + tag)

# ============================== Farmers
add('farmers', 'tractor', 'トラクター', 'トラクター', 'fa:items/tractor',
    '地面に置いて右クリックで乗り、W/Sで前後、マウスで向きを変えます。Shiftで降り、スニーク＋右クリックでインベントリ（燃料・作業機・荷台27枠）。作業機を付けると、通った所の左右3マス分を自動で作業します。'
    '燃料は石炭・木炭などのかまど燃料、バイオ燃料（燃料缶・バケツ）、RF/FEの電池。GUIの「回収」でアイテムに戻せます（中身ごと）。',
    [('燃料タンク', '400,000 RF 相当'), ('走行', '10 RF/t（動いている間）'), ('作業', '1ブロック 20 RF'), ('換算', 'バイオ燃料 1 mB = 20 RF／かまど燃料 1 tick = 10 RF')],
    S([' G ', 'IFI', 'MBM'], dict(G='glass', I='iron', F='furnace', B='ironblock', M='minecart')), 'tractor 乗り物')
add('farmers', 'plow', '耕うん機', 'トラクター', 'fa:items/plow',
    'トラクターの作業機。通った所の草・土を耕地にします（上の草も刈る）。',
    [('作業', '左右3マス／1ブロック 20 RF')], S(['III', 'HHH'], dict(I='iron', H='hoe')), 'attachment plow 作業機')
add('farmers', 'seeder', '種まき機', 'トラクター', 'fa:items/seeder',
    'トラクターの作業機。荷台の種・苗を、通った所の耕地に植えます（小麦・ニンジン・ジャガイモ・このMODの作物など）。',
    [('作業', '左右3マス／1ブロック 20 RF')], S(['ICI', 'IDI'], dict(I='iron', C='chest', D='dispenser')), 'attachment seeder 作業機')
add('farmers', 'harvester', '収穫機', 'トラクター', 'fa:items/harvester',
    'トラクターの作業機。育ちきった作物を刈って荷台に入れ、種が出る作物は植え直します。カボチャ・スイカ・サトウキビ（根元は残す）、イチゴ（株は残して実だけ）も収穫。',
    [('作業', '左右3マス／1ブロック 20 RF')], S(['SSS', 'ICI'], dict(S='sword', I='iron', C='chest')), 'attachment harvester 作業機')
add('farmers', 'spreader', '肥料散布機', 'トラクター', 'fa:items/spreader',
    'トラクターの作業機。荷台の高級肥料か骨粉で、通った所の作物を育てます。高級肥料1個で8か所、骨粉1個で1か所。',
    [('作業', '左右3マス／1ブロック 20 RF')], S(['IBI', 'IDI'], dict(I='iron', B='bucket', D='dispenser')), 'attachment spreader 作業機')
add('farmers', 'fuel_can', '燃料缶', 'トラクター', 'fa:items/can_biofuel',
    'バイオ燃料を1,000 mB入れて運べる缶。精製機で詰め、トラクターの燃料枠に入れて使います（空き缶は荷台に戻る）。',
    [('容量', 'バイオ燃料 1,000 mB')], S(['II ', 'I I', 'III'], dict(I='iron'), 2), 'can fuel 燃料')
add('farmers', 'fertilizer', '高級肥料', '農業', 'fa:items/fertilizer',
    '地面の作物に使うと、周り5×5をまとめて育てます。肥料散布機に入れると1個で8か所に使えます。',
    [('範囲', '5×5'), ('散布機', '1個で8か所')], L(['bonemeal', 'bonemeal', 'bonemeal', 'flesh', 'dirt'], 2), 'fertilizer 肥料')
add('farmers', 'sprinkler', 'スプリンクラー', '農業', 'fa:blocks/sprinkler_top',
    '周り9×9の作物の成長を早め、耕地を湿らせます。水源の隣に置けば水は減りません。そうでなければパイプで水を入れます（1回1 mB）。右クリックで状態を表示。',
    [('範囲', '9×9'), ('効果', '2秒ごとに6回分の成長'), ('水', '水源の隣なら不要')], S([' I ', 'IBI', ' I '], dict(I='iron', B='bucket')), 'sprinkler 水')
add('farmers', 'scarecrow', 'かかし', '農業', 'fa:blocks/scarecrow',
    '周り17×17（上下4マス）で、耕地が踏み荒らされず、モンスターが湧かず、近づくモンスターを追い払い、畑に入った動物を追い出します（柵の中の家畜はそのまま）。',
    [('範囲', '17×17、上下4マス')], S([' P ', 'SHS', ' S '], dict(P='pumpkin', S='stick', H='hay')), 'scarecrow 防衛')
add('farmers', 'feeder', '自動給餌機', '畜産', 'iso:feeder',
    '中のエサで、周り11×11の大人の動物を5分ごとに2匹1組で繁殖させます（相手のいない1匹にはやらない）。同じ種類が64匹以上で止まります。GUIの「範囲」で働く範囲を枠で表示。',
    [('範囲', '11×11（上下 -2〜+3）'), ('間隔', '5分（設定で変更可）'), ('上限', '同じ種類64匹')], S(['P P', 'PHP', 'PPP'], dict(P='planks', H='hay')), 'feeder 繁殖 動物')
add('farmers', 'butcher', '屠殺機', '畜産', 'iso:butcher',
    '自動給餌機の上に置くと同じ範囲で働きます。同じ種類の動物が「開始数」以上いると、大人を「処理数」だけ処理し、ドロップを中（18枠）に、経験値をためます。子ども・名札付き・リード付き・飼いならした動物は対象外で、大人は必ず2匹残します。',
    [('開始数', '初期20（3〜256）'), ('処理数', '初期5（1〜64）'), ('間隔', '10秒')], S(['III', 'ISI', 'IHI'], dict(I='iron', S='sword', H='hopper')), 'butcher 屠殺 畜産')
add('farmers', 'silo', 'サイロ', '保管', 'iso:silo',
    '1種類のアイテムを16,384個までしまえます。アイテムを持って右クリックで持ち物の同じ物を全部入れ、素手で右クリックでGUI。ホッパーで上・横から入れ、下から出せます。壊しても中身はそのまま。',
    [('容量', '1種類 16,384個（設定で変更可）')], S(['IGI', 'ICI', 'IGI'], dict(I='iron', G='glass', C='chest')), 'silo 倉庫 保管')
add('farmers', 'refinery', 'バイオ燃料精製機', '燃料', 'iso:refinery',
    '作物・種・苗木・葉などから1秒に1個ずつバイオ燃料を作ります。空の燃料缶やバケツを入れると詰めます。パイプで燃料を取り出せます。',
    [('作物1個', '60 mB'), ('種', '20 mB'), ('苗木', '40 mB'), ('干草の俵', '540 mB'), ('タンク', '8,000 mB')],
    S(['IBI', 'FKF', 'IRI'], dict(I='iron', B='bucket', F='furnace', K='cauldron', R='redstone')), 'refinery biofuel 燃料')
add('farmers', 'fuel_station', '給油・充電スタンド', '燃料', 'iso:fuel_station',
    'RF/FE（ケーブル）とバイオ燃料（パイプ）をためて、2マス以内に止めたトラクターに自動で補給します。右クリックで残量を表示。',
    [('蓄電', '1,000,000 RF'), ('燃料', '16,000 mB'), ('補給', '2,000 RF/t・50 mB/t')],
    S(['IRI', 'BXB', 'IRI'], dict(I='iron', R='rsblock', B='bucket', X='ironblock')), 'station 給油 充電')
add('farmers', 'biofuel', 'バイオ燃料', '燃料', 'fa:blocks/biofuel_still',
    '精製機で作る液体燃料。トラクターと給油スタンドで使います。燃料缶・バケツ・パイプで運べます。',
    [('トラクター', '1 mB = 20 RF 相当')], None, 'biofuel 液体')
CROPS = [
    ('rice_seedling', '稲の苗', 'fa:items/rice_seedling', '耕地に植えると稲が育ちます。4マス以内に水がないと育ちません。', L(['@rice'], 2), 'rice 米 種'),
    ('rice', '米', 'fa:items/rice', '稲から取れる米。ご飯・味噌・納豆ご飯の材料。', None, 'rice 米 作物'),
    ('tomato_seeds', 'トマトの種', 'fa:items/tomato_seeds', '耕地に植えるとトマトが育ちます。', L(['@tomato'], 2), 'tomato 種'),
    ('tomato', 'トマト', 'fa:items/tomato', 'そのまま食べられます（満腹度3）。ピザの材料。', None, 'tomato 作物'),
    ('corn_seeds', 'トウモロコシの種', 'fa:items/corn_seeds', '耕地に植えるとトウモロコシが育ちます。', L(['@corn'], 2), 'corn 種'),
    ('corn', 'トウモロコシ', 'fa:items/corn', 'そのまま食べられます（満腹度2）。焼くと焼きトウモロコシ。', None, 'corn 作物'),
    ('soybean', '大豆', 'fa:items/soybean', '耕地に植えると大豆が育ち、そのまま食べることも（満腹度1）。納豆・醤油・味噌の材料。', None, 'soybean 大豆 作物 種'),
    ('strawberry', 'イチゴ', 'fa:items/strawberry', '草・土・耕地に右クリックで植えると株になり、実がなったら右クリックで摘めます（株は残って、また実をつける）。骨粉・スプリンクラーも効きます。草を壊すとたまに出ます。', None, 'strawberry いちご 苺 作物'),
]
for cid, name, icon, desc, rec, tag in CROPS:
    add('farmers', cid, name, '作物', icon, desc, [], rec, tag)
FOODS = [
    ('gohan', 'ご飯', 'fa:items/gohan', 8, 'お茶碗のご飯。食べるとボウルが戻ります。寿司に使うとボウルが戻ります。', L(['@rice', '@rice', '@rice', 'bowl'])),
    ('grilled_corn', '焼きトウモロコシ', 'fa:items/grilled_corn', 6, 'かまどでトウモロコシを焼いたもの。', F('@corn')),
    ('roasted_soybean', '炒り大豆', 'fa:items/roasted_soybean', 4, 'かまどで大豆を炒ったもの。', F('@soybean')),
    ('butter', 'バター', 'fa:items/butter', 0, '料理の材料（バターパン）。バケツは戻ります。', L(['milk'], 2)),
    ('cheese', 'チーズ', 'fa:items/cheese', 3, 'そのまま食べられ、ピザの材料にも。バケツは戻ります。', L(['milk', 'milk'], 3)),
    ('butter_bread', 'バターパン', 'fa:items/butter_bread', 7, 'パンにバターを塗ったもの。', L(['bread', '@butter'])),
    ('pizza', 'ピザ', 'fa:items/pizza', 10, '小麦の生地にトマトとチーズ。', L(['wheat', 'wheat', 'wheat', '@tomato', '@cheese', '@cheese'])),
    ('natto', '納豆', 'fa:items/natto', 3, '大豆をわら（小麦）で発酵させたもの。', L(['@soybean', '@soybean', '@soybean', 'wheat'], 2)),
    ('soy_sauce', '醤油', 'fa:items/soy_sauce', 0, '料理の材料（寿司）。使うと瓶が戻ります。バケツも戻ります。', L(['@soybean', '@soybean', 'wheat', 'water', 'bottle'])),
    ('miso', '味噌', 'fa:items/miso', 0, '料理の材料（味噌汁）。米を麹がわりに使います。', L(['@soybean', '@soybean', '@soybean', '@rice'], 2)),
    ('miso_soup', '味噌汁', 'fa:items/miso_soup', 6, '豆腐とネギ入り。食べるとボウルが戻ります。', L(['@miso', 'bowl', 'water'])),
    ('sashimi', '刺身', 'fa:items/sashimi', 3, '生のタラか生の鮭をさばいたもの。', L(['fish'], 2)),
    ('sushi', '寿司', 'fa:items/sushi', 4, 'ご飯と刺身と醤油で4貫。ボウルと瓶は戻ります。', L(['@sashimi', '@sashimi', '@gohan', '@soy_sauce'], 4)),
    ('natto_gohan', '納豆ご飯', 'fa:items/natto_gohan', 11, '納豆をのせたご飯。食べるとボウルが戻ります。', L(['@natto', '@rice', '@rice', '@rice', 'bowl'])),
]
for cid, name, icon, hunger, desc, rec in FOODS:
    add('farmers', cid, name, '料理', icon, desc, [('満腹度', str(hunger) if hunger else '食べられない（材料）')], rec, 'food 料理 食べ物')

# ============================== small mods (features)
add('anchorpoints', 'anchor_list', 'アンカー一覧（Bキー）', '機能', 'misc:anchorpoints',
    '今いる場所を名前とアイコン付きで登録し、一覧から選んで追跡・テレポートします。一覧は並べ替えと絞り込みができます。自分だけ／全員共通を選べます。',
    [('キー', 'B（操作設定で変更可）'), ('テレポート', 'OPかクリエイティブのみ、別ディメンションも可'), ('追跡表示', '同じディメンションの地点の方向と距離')], None, 'anchor waypoint ウェイポイント')
add('megastacks', 'megastacks_cmd', 'スタック上限と /megastacks', '機能', 'misc:megastacks',
    '64個の物は1280個（初期値）、16個の物はその1/4、1個の物は1個のまま。チェスト・かまど・他MODのインベントリ（IItemHandler）の上限も広がります。OPは /megastacks <数> で変更でき、接続中の全員に送られます。128個以上の個数だけ通信形式が変わるので、サーバーと全員が同じ版である必要があります。',
    [('初期値', '1280'), ('範囲', '1〜100,000'), ('コマンド', '/megastacks <数>（OP）')], None, 'stack スタック コマンド')
add('guiscaleplus', 'guiscale_input', 'GUIの大きさの数値入力', '機能', 'misc:guiscaleplus',
    'ビデオ設定の「GUIの大きさ」ボタンを押すと入力画面が開きます。×3.25 のように数値で入れるか、-0.5／-0.1／-0.05／+0.05／+0.1／+0.5 のボタンで調整。画面に収まる大きさまで選べます。',
    [('刻み', '0.05'), ('対象', 'クライアントのみ')], None, 'gui scale 拡大 retina')
add('playerlocator', 'locator_hud', '位置表示（Lキー）', '機能', 'misc:playerlocator',
    'ほかのプレイヤーの名前、方向（矢印）、距離、高さの差、いるディメンションを画面右上に一覧表示します。0.5秒ごとに更新。Lキーで表示のオン・オフ。',
    [('キー', 'L'), ('更新', '0.5秒ごと'), ('コスト', 'なし')], None, 'player locator 位置 マルチ')
