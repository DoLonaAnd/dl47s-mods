# -*- coding: utf-8 -*-
"""Manual chapters (HTML fragments) shared by the web page and the PDF. {icon:...} and {recipe:...} are expanded by the builders."""

MANUAL = []


def ch(mod, id, title, html):
    MANUAL.append(dict(mod=mod, id=id, title=title, html=html))


ch('all', 'install', 'はじめに・導入', '''
<p>この説明書は、Minecraft 1.12.2（Forge 14.23.5）用の自作MOD 6本についてまとめたものです。</p>
<table class="stack"><thead><tr><th>MOD</th><th>版</th><th>必要な所</th></tr></thead><tbody>
<tr><td>DL47s RedPower</td><td>2.7.0</td><td>サーバーと全員</td></tr>
<tr><td>DL47s Farmers</td><td>1.1.0</td><td>サーバーと全員</td></tr>
<tr><td>Anchor Points</td><td>1.3.0</td><td>サーバーと使う人</td></tr>
<tr><td>Mega Stacks</td><td>1.0.4</td><td>サーバーと全員（版をそろえる）</td></tr>
<tr><td>GUI Scale Plus</td><td>1.0.1</td><td>使う人だけ</td></tr>
<tr><td>Player Locator</td><td>1.0.0</td><td>サーバーと全員</td></tr>
</tbody></table>
<h4>入れ方</h4>
<ul>
<li>一括の <b>mods.zip</b> を展開し、中の jar を Prism のインスタンスの <code>mods</code> フォルダに入れます。zip のまま入れないでください。</li>
<li>どのMODも jar のファイル名に版が入っていないので、新しい版を入れると古い版が上書きされます。</li>
<li>マルチでは、サーバーにも同じ版を入れてください。特に Mega Stacks は版がずれると切断されます。</li>
</ul>
<div class="note">ブロックやアイテムを追加する RedPower・Farmers は、サーバーと参加者全員に必要です。片方だけでは接続できません。</div>
''')

# ------------------------------------------------------------------ RedPower
ch('redpower', 'rp-basics', 'RedPower：基本のしくみ', '''
<ul>
<li><b>RF/t</b> は1tick（1/20秒）あたりのエネルギー量です。20 RF/t なら1秒に400 RF。</li>
<li>発電機・ソーラーパネルは、<b>隣の6面のブロックへ自動で送電</b>します。ケーブルは要りません。</li>
<li>電気は Forge Energy（FE）。Mekanism・Thermal・Ender IO などのケーブル・機械・充電器とそのままつながります（1 RF = 1 FE）。</li>
<li>送り先がなく内部バッファが満タンになると発電を止め、燃料も減りません。</li>
<li>アイテムはクリエイティブタブ「DL47s RedPower」にまとまっています。</li>
</ul>''')
ch('redpower', 'rp-power', 'RedPower：発電と蓄電', '''
<p>昼間はソーラーパネル、夜も動かしたいなら風力・地熱・バイオ・牛乳の発電機を組み合わせ、RFタンクにためて機械へ配ります。</p>
<div class="grid2">{icon:solar_panel_basic}{icon:solar_panel_advanced}{icon:solar_panel_ultimate}{icon:generator_wind}{icon:generator_geothermal}{icon:generator_bio}{icon:generator_milk}{icon:rf_tank_small}{icon:rf_tank_medium}{icon:rf_tank_large}</div>
<h4>RFタンクの面の設定</h4>
<p>右クリックでGUIを開き、上・下・北・南・西・東の各ボタンで <b>入力 → 出力 → 無効</b> を切り替えます。ボタンの横にその面の隣のブロック名が出るので向きが分かります。「全入力」「全出力」で6面をまとめて変更。入出力の上限は6面の合計にかかります。タンク同士は「出力面 → 入力面」でつなげます。</p>
<h4>アップグレード</h4>
<p>スピード・コストのアップグレードを持って発電機を右クリックすると装着（各最大4個）。スニーク＋素手の右クリックで全部外せます。風力・地熱に付けられるのはスピードだけです。</p>
<div class="note">構成例：屋根に究極ソーラーパネル、地下の溶岩湖の横に地熱発電機を並べ、RFタンク（大）の入力面に集める。タンクの出力面を機械が並んだ列に向ける。</div>''')
ch('redpower', 'rp-machines', 'RedPower：機械', '''
<p>どの機械も右クリックでGUIが開き、ホッパーやパイプでの搬入・搬出に対応しています。右上の電源ボタンでオン・オフでき、状態（「粉砕中」「RF不足」など）が表示されます。</p>
<div class="grid2">{icon:crusher}{icon:repairer}{icon:incubator}{icon:charger}</div>
<h4>粉砕ブロックの経験値</h4>
<p>鉱石などを壊したときの経験値は機械にたまります（シルクタッチのときは出ません）。GUIの欄に数値を入れて「取り出す」か「全部」で受け取れます。</p>
<h4>植物培養器の設定</h4>
<p>「種1個あたりのRF」を欄に入力するか、−10／−1／+1／+10 で変えます。1 RF で成長60 tick分、1回の収穫に6,000 tick必要なので、100 RF なら6秒ごとに収穫します。それより多くしても速くはなりません。</p>''')
ch('redpower', 'rp-gear', 'RedPower：RF装備とチップ', '''
<p>RFで動く装備は耐久がなく壊れません。残りのRFはアイテムのバーと説明に出ます。充電はRFチャージャー、修理台、または他MODの充電器で。</p>
<div class="grid2">{icon:rf_sword}{icon:rf_gun}{icon:rf_rifle}{icon:rf_railgun}{icon:rf_assault_rifle}{icon:rf_lance}{icon:rf_jetpack}{icon:energy_shield}</div>
<ul>
<li><b>スニーク＋右クリック</b>（ソード・銃・ランス）：モードを 弱 → 通常 → 強 に切り替え。強いほどダメージもRF消費も大きくなります。</li>
<li><b>RFライフル</b>：右クリックで1発ずつ。<b>Zキー</b>を押している間スコープでズーム。</li>
<li><b>RFレールガン</b>：右クリック長押しで構え（1秒）→チャージ（2.5秒で最大）、離すと敵を貫通するビーム。構えている間は向きを変えるだけで移動できません。</li>
<li><b>RFアサルトライフル</b>：右クリック長押しで連射。</li>
<li><b>RFランス</b>：左クリックで前に突きながら移動。ダッシュ中はダメージ1.5倍・距離もアップ。</li>
<li><b>左手にチップを持ってスニーク＋右クリック</b>：チップを取り付け（1つの装備に最大4個）。</li>
<li><b>左手にチップリムーバーを持ってスニーク＋右クリック</b>：付いているチップを全部外して返します（リムーバーは減りません）。</li>
<li><b>改造台</b>（ブロック）：左のマスに装備、右の4マスがその装備のチップ。チップを入れれば取り付け、取り出せば取り外し。6列あるので6個まで同時に編集できます。</li>
</ul>
<h4>チップ</h4>
<div class="grid2">{icon:chip_fire}{icon:chip_stun}{icon:chip_power}{icon:chip_efficiency}{icon:chip_capacity}{icon:chip_defense}{icon:chip_fireproof}{icon:chip_remover}{icon:mod_table}</div>
<p>チップはどれも「金・レッドストーンで囲み、中央に素材」の形です。中央の素材でチップが決まります。</p>''')
ch('redpower', 'rp-armor', 'RedPower：RFアーマー', '''
<p>ヘルメット・胸当て・レギンス・ブーツの4部位。Lv1でダイヤの防具と同じ防御、強化キットでLv3まで上がり、ダイヤを超えます。RFが切れても鉄の防具相当の防御は残ります。</p>
<div class="grid2">{icon:rf_helmet}{icon:rf_chestplate}{icon:rf_leggings}{icon:rf_boots}{icon:rf_armor_kit_2}{icon:rf_armor_kit_3}</div>
<table class="stack"><thead><tr><th>レベル</th><th>防御（4部位合計）</th><th>強靭さ</th><th>加速</th><th>落下軽減</th><th>最大RF</th></tr></thead><tbody>
<tr><td>Lv1</td><td>20</td><td>2</td><td>+20%</td><td>50%</td><td>30万</td></tr>
<tr><td>Lv2</td><td>23</td><td>3</td><td>+35%</td><td>75%</td><td>45万</td></tr>
<tr><td>Lv3</td><td>26</td><td>4</td><td>+50%</td><td>100%</td><td>60万</td></tr>
<tr><td>RF切れ</td><td>15</td><td>0</td><td>停止</td><td>停止</td><td>—</td></tr>
</tbody></table>
<h4>操作</h4>
<ul>
<li><b>Nキー</b>：ヘルメットの暗視ON/OFF。<b>Vキー</b>：レギンスの加速ON/OFF（操作設定の「DL47s RedPower」で変更可）。</li>
<li>手に持ってスニーク＋右クリック：その部位の機能ON/OFF。</li>
<li>強化：装備を右手、強化キットを左手に持ってスニーク＋右クリック。キット1個で1部位が1段階上がります。</li>
<li>チップ：容量・効率・防御（防御+1）、胸当てには耐火チップも付けられます。</li>
<li>ブーツを履いて地上で<b>後ろキー（S）を素早く2回</b>押すとバックステップ。Lv1 約3マス／Lv2 約4マス／Lv3 約5マス後ろへ跳びます（1回200 RF）。</li>
<li>ブーツの落下ダメージ軽減は、ON/OFFに関係なく常に効きます（RFがある間）。OFFで止まるのはジャンプ強化と段差のぼりです。</li>
</ul>
<h4>ジェットパックの強化と組み込み</h4>
<p>RFジェットパックも同じ強化キットでLv3まで上がります。</p>
<table class="stack"><thead><tr><th>レベル</th><th>上昇の速さ</th><th>消費（上昇中）</th><th>最大RF</th></tr></thead><tbody>
<tr><td>Lv1</td><td>×1.0</td><td>40 RF/t</td><td>50万</td></tr>
<tr><td>Lv2</td><td>×1.3</td><td>30 RF/t</td><td>75万</td></tr>
<tr><td>Lv3</td><td>×1.7</td><td>20 RF/t</td><td>100万</td></tr>
</tbody></table>
<p><b>同じLvのRF胸当てとジェットパック</b>は合体できます。胸当てを右手、ジェットパックを左手に持ってスニーク＋右クリック。「RF胸当て＋ジェット」になり、胸当ての防御のままジェットで飛べます。</p>
<ul>
<li>RFは2つの合計を引き継ぎ、最大RFも2つ分になります（Lv1 80万／Lv2 120万／Lv3 160万）。</li>
<li>チップも合わせて引き継ぎます。合計が4個を超えるときや、同じチップが上限を超えるときは合体できません（チップリムーバーで先に外せば合体できます）。</li>
<li>手に持ってスニーク＋右クリックでジェットのON/OFF。強化キットを使うと胸当てとジェットが一緒に上がります。</li>
<li>一度組み込んだジェットは外せません。</li>
</ul>
<div class="note">ジェットは噴射している間だけ落下ダメージを受けません。噴射をやめてから落ちた分はダメージを受けるので、RFブーツLv3と組み合わせると安心です。</div>
<div class="note">RFは機能を使っている間（暗視・水中呼吸・歩行中の加速・ブーツ）と、ダメージを受けたときに使います。消費は1秒ごとにまとめて記録します。</div>''')
ch('redpower', 'rp-config', 'RedPower：設定ファイル', '''
<p><code>config/dl47sredpower.cfg</code> で数値を変えられます（サーバーとクライアントで同じにしてください）。</p>
<table class="stack"><thead><tr><th>項目</th><th>初期値</th></tr></thead><tbody>
<tr><td>generator / wind_max_rf_per_tick</td><td>32</td></tr>
<tr><td>generator / geothermal_rf_per_lava</td><td>8</td></tr>
<tr><td>generator / bio_rf_per_tick</td><td>16</td></tr>
<tr><td>generator / milk_rf_per_tick ・ milk_mb_per_tick ・ milk_tank_mb</td><td>40 ・ 2 ・ 8000</td></tr>
<tr><td>machine / crusher_rf_per_block ・ crusher_blocks_per_tick</td><td>20 ・ 8</td></tr>
<tr><td>machine / repairer_rf_per_durability_point</td><td>50</td></tr>
<tr><td>machine / incubator_growth_ticks</td><td>6000</td></tr>
<tr><td>machine / charger_per_slot_rf</td><td>5000</td></tr>
</tbody></table>''')

# ------------------------------------------------------------------ Farmers
ch('farmers', 'fa-tractor', 'Farmers：トラクター', '''
<p>トラクターは畑仕事をまとめて片づける乗り物です。作業機を1つ付けて走るだけで、左右3マスの幅で作業します。</p>
<div class="grid2">{icon:tractor}{icon:plow}{icon:seeder}{icon:harvester}{icon:spreader}{icon:fuel_can}</div>
<ol>
<li>トラクターを地面に置き、<b>スニーク＋右クリック</b>でインベントリを開きます。</li>
<li><b>燃料枠</b>に石炭・木炭、燃料缶、RFの電池のどれかを入れます。</li>
<li><b>作業機の枠</b>に耕うん機・種まき機・収穫機・肥料散布機のどれかを入れます。</li>
<li>種まき機なら種、肥料散布機なら高級肥料か骨粉を<b>荷台</b>に入れます。収穫物も荷台に入ります。</li>
<li>右クリックで乗り、W/Sとマウスで走ります。Shiftで降ります。</li>
</ol>
<div class="note">いつもの順番：耕うん機で耕す → 種まき機で植える → 育ったら収穫機。肥料散布機をはさむと早く育ちます。作業を止めたいときはGUIの「作業」ボタンでOFFにできます。</div>''')
ch('farmers', 'fa-farm', 'Farmers：畑の設備と作物', '''
<div class="grid2">{icon:sprinkler}{icon:scarecrow}{icon:fertilizer}{icon:rice_seedling}{icon:tomato_seeds}{icon:corn_seeds}{icon:soybean}{icon:strawberry}</div>
<ul>
<li><b>作物</b>：米・トマト・トウモロコシ・大豆は耕地に植える普通の作物で、4段階で育ちます。種は草を壊すと出ます。稲は4マス以内に水が必要です。</li>
<li><b>イチゴ</b>は草・土・耕地に植える株。実を摘んでも株が残り、また実をつけます。</li>
<li><b>スプリンクラー</b>を畑の真ん中に、<b>かかし</b>を畑の端に置けば、成長が早まり、踏み荒らしもモンスターも防げます。</li>
</ul>''')
ch('farmers', 'fa-animals', 'Farmers：畜産（自動給餌機と屠殺機）', '''
<div class="grid2">{icon:feeder}{icon:butcher}{icon:silo}</div>
<ol>
<li>柵で囲った中に<b>自動給餌機</b>を置き、エサ（小麦・ニンジン・種など）を入れます。ホッパーで補充できます。</li>
<li>5分ごとに、範囲内の大人の動物を2匹1組で繁殖させます。同じ種類が64匹になると止まります。</li>
<li>給餌機の<b>真上に屠殺機</b>を置くと、同じ範囲で、決めた数を超えた分の大人を処理します。ドロップは屠殺機の中に、経験値はGUIのボタンで受け取ります。</li>
<li>屠殺機の横や上にパイプ（Mekanism のロジスティカルトランスポーターなど）をつなげば、ドロップをチェストや<b>サイロ</b>へ流せます（ホッパーは上の物しか吸わないので使えません）。</li>
</ol>
<div class="note">GUIの「範囲」ボタンで、働く範囲を黄色の枠で表示できます（壁越しにも見えます。表示は押した人の画面だけ）。</div>''')
ch('farmers', 'fa-fuel', 'Farmers：バイオ燃料', '''
<div class="grid2">{icon:refinery}{icon:fuel_station}{icon:biofuel}{icon:fuel_can}</div>
<p>収穫した作物や種を<b>精製機</b>に入れるとバイオ燃料になります。空の燃料缶を入れれば詰めてくれます。<b>給油・充電スタンド</b>にパイプで燃料を、ケーブルで電気を入れておくと、2マス以内に止めたトラクターへ自動で補給します。</p>''')
ch('farmers', 'fa-food', 'Farmers：料理', '''
<p>どれも形を問わないクラフトです。バケツ・醤油の瓶・寿司に使ったご飯のボウルは、クラフトすると戻ってきます。</p>
<div class="grid2">{icon:gohan}{icon:natto_gohan}{icon:sushi}{icon:sashimi}{icon:miso_soup}{icon:pizza}{icon:butter_bread}{icon:cheese}{icon:butter}{icon:natto}{icon:soy_sauce}{icon:miso}{icon:grilled_corn}{icon:roasted_soybean}</div>''')
ch('farmers', 'fa-config', 'Farmers：設定ファイル', '''
<p><code>config/dl47sfarmers.cfg</code> で数値を変えられます。</p>
<table class="stack"><thead><tr><th>項目</th><th>初期値</th></tr></thead><tbody>
<tr><td>tractor / capacity_rf ・ rf_per_tick_moving ・ rf_per_block_worked</td><td>400000 ・ 10 ・ 20</td></tr>
<tr><td>tractor / rf_per_mb_biofuel ・ rf_per_furnace_tick</td><td>20 ・ 10</td></tr>
<tr><td>sprinkler / radius ・ water_mb_per_growth</td><td>4 ・ 1</td></tr>
<tr><td>scarecrow / radius</td><td>8</td></tr>
<tr><td>feeder / radius ・ max_animals ・ interval_seconds</td><td>5 ・ 64 ・ 300</td></tr>
<tr><td>silo / capacity</td><td>16384</td></tr>
<tr><td>station / rf_per_tick ・ mb_per_tick</td><td>2000 ・ 50</td></tr>
</tbody></table>''')

# ------------------------------------------------------------------ small mods
ch('others', 'small', '小さなMOD 4本', '''
<h4>{icon:anchor_list} Anchor Points</h4>
<p>Bキーで一覧。今いる場所を名前とアイコン付きで登録し、選ぶと方向と距離が画面に出ます。自分だけ／全員共通を選べ、OPかクリエイティブならテレポートもできます。</p>
<ul>
<li>一覧の左端の <b>☆</b> を押すとお気に入り。「表示: ★ お気に入り」で絞り込めます。</li>
<li>その下の <b>△</b> を押すとピン留め。並び順に関係なく一覧のいちばん上に表示されます。</li>
<li>お気に入りとピン留めは自分のPC（<code>config/anchorpoints_marks.txt</code>）に保存され、ほかの人には影響しません。</li>
<li>地点を選んで「編集」→「位置: そのまま」を押すと「現在地に変更する」に切り替わり、保存するとその地点が今いる場所（ディメンションも）に移ります。名前・アイコンなどはそのまま。</li>
<li>登録するとき名前を空のままにすると「アンカー 番号」の名前になります（入力欄に薄く表示）。</li>
</ul>
<h4>{icon:megastacks_cmd} Mega Stacks</h4>
<p>64個の物が1280個まで重なります（16個の物はその1/4）。OPは <code>/megastacks 数</code> で変更。サーバーと全員が同じ版でないと、大きなスタックを動かしたときに切断されます。</p>
<h4>{icon:guiscale_input} GUI Scale Plus</h4>
<p>ビデオ設定の「GUIの大きさ」を押すと、×3.25 のような数値で設定できます。高解像度の画面向け。自分のPCにだけ入れればよいMODです。</p>
<h4>{icon:locator_hud} Player Locator</h4>
<p>ほかのプレイヤーの方向・距離・高さ・ディメンションを右上に表示。Lキーで表示のオン・オフ。</p>''')
ch('all', 'trouble', '困ったときは', '''
<table class="stack"><thead><tr><th>症状</th><th>確認すること</th></tr></thead><tbody>
<tr><td>マルチで接続できない／切断される</td><td>サーバーと自分の jar の版が同じか。特に Mega Stacks と RedPower・Farmers。</td></tr>
<tr><td>アイテム名が英語の記号（item.～.name）になる</td><td>古い版が残っていないか。最新の jar を入れ直す。</td></tr>
<tr><td>発電機が動かない</td><td>右クリックで理由を確認。送電先がなく満タン、風力は高さ不足、ソーラーは夜や屋根など。</td></tr>
<tr><td>トラクターが作業しない</td><td>燃料・作業機・荷台の種／肥料、GUIの「作業」がONか。</td></tr>
<tr><td>屠殺機が動かない</td><td>自動給餌機の真上にあるか、電源ON、開始数に届いているか。</td></tr>
</tbody></table>
<p>どれも当てはまらないときは、<code>logs/latest.log</code>（クラッシュしたら <code>crash-reports</code>）の中身を添えて報告してください。</p>''')
