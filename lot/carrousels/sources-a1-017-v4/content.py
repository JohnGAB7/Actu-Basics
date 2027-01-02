TAG="A1 · PREPOSITIONS OF PLACE"
def card(fr,en,note="",pad="26px 40px"):
    return f'<div class="card" style="padding:{pad}"><div class="fr">{fr}</div><div class="en">{en}</div>'+(f'<div class="note">{note}</div>' if note else '')+'</div>'
def col(*c,gap=22): return f'<div style="margin-top:46px;display:flex;flex-direction:column;gap:{gap}px">'+''.join(c)+'</div>'
def bad(w,r): return f'<div class="card" style="padding:28px 40px"><div class="wrong" style="font-size:42px"><span class="mark">✕</span><span class="t">{w}</span></div><div class="right" style="font-size:42px;margin-top:14px"><span class="mark">✓</span><span>{r}</span></div></div>'
S={
1:("dark",'<div class="kicker">5-second challenge</div><h1><span class="hl">On</span> the bus or <span class="hl">in</span> the bus?</h1><div class="card" style="margin-top:64px"><div class="en" style="font-size:58px">I\'m ____ the bus. I\'m arriving at six.</div></div><p class="lead" style="margin-top:52px">Choose your answer, then check. One form is the usual one. The other is possible too.</p>'),
2:("light",'<div class="kicker">The answer</div><h2>I\'m <span class="hl">on</span> the bus.</h2>'+col(
 card("You travel by bus: you are a passenger",'I\'m <b class="v">on</b> the bus.',"The usual form for a passenger."),
 card("You think about the inside of the bus",'It was raining, so we waited <b class="v">in</b> the bus.',"Possible too: inside, not outside."))+'<p class="lead" style="margin-top:42px">“In the bus” is <b>not a mistake</b>. It is less usual, and it says something a little different.</p>'),
3:("dark",'<div class="kicker">The mind picture</div><h2>Volume, surface, point.</h2>'+col(
 card("in · inside a space or an area",'<b class="v">in</b> the kitchen · <b class="v">in</b> a box · <b class="v">in</b> Belgium'),
 card("on · on a surface",'<b class="v">on</b> the table · <b class="v">on</b> the wall · <b class="v">on</b> page 12'),
 card("at · a point, a place where you do something",'<b class="v">at</b> the door · <b class="v">at</b> the bus stop · <b class="v">at</b> school'))),
4:("light",'<div class="kicker">Transport</div><h2>You are the passenger: which word?</h2>'+col(
 card("bus, train, plane · you can usually stand up",'<b class="v">on</b> the bus · <b class="v">on</b> the train · <b class="v">on</b> the plane'),
 card("car, taxi",'<b class="v">in</b> the car · <b class="v">in</b> a taxi'),
 card("bike, motorbike",'<b class="v">on</b> my bike'))+'<p class="lead" style="margin-top:42px">“On the car” means on the roof!</p>'),
5:("light",'<div class="kicker">Position words</div><h2 style="font-size:66px">Where is it, compared with something else?</h2><div style="margin-top:42px;display:grid;grid-template-columns:1fr 1fr;gap:18px">'+''.join(card(a,b,pad="20px 34px") for a,b in [("sous","under"),("à côté de","next to"),("entre (deux)","between"),("derrière","behind"),("devant","in front of"),("en face de","opposite"),("près de","near"),("au-dessus de","above")])+'</div>'),
6:("dark",'<div class="kicker">The false friend</div><h2>« En face de » is <span class="hl">opposite</span>.</h2>'+col(
 card("devant",'There\'s a tree <b class="v">in front of</b> my window.'),
 card("en face de · across the street, face to face",'The school is <b class="v">opposite</b> the church.'))+'<p class="lead" style="margin-top:42px">And no “of” after near: near the station.</p>'),
7:("light",'<div class="kicker">Fixed expressions</div><h2>Learn these as blocks.</h2>'+col(
 card("no article",'<b class="v">at</b> home · <b class="v">at</b> work · <b class="v">in</b> bed'),
 card("pictures",'<b class="v">in</b> the photo · <b class="v">on</b> the left'),
 card("floors and streets",'<b class="v">on</b> the first floor · <b class="v">on</b> the corner'))),
8:("dark",'<div class="kicker">3 real mistakes</div><h2>Spot them before they spot you.</h2>'+col(
 bad("I live at Paris.",'I live <span class="hl">in</span> Paris.'),bad("I'm at the home.",'I\'m <span class="hl">at</span> home.'),bad("near of the station",'<span class="hl">near</span> the station'),gap=26)),
9:("dark",'<div class="kicker">Your turn</div><h2>in, on, at or opposite?</h2>'+col(
 card("Je suis dans le train, j'arrive à six heures.","1. I'm ____ the train. I'm arriving at six.",pad="22px 38px"),card("Les enfants sont à l'école.","2. The children are ____ school.",pad="22px 38px"),card("Mon frère habite au Canada.","3. My brother lives ____ Canada.",pad="22px 38px"),card("La pharmacie est en face de la banque.","4. The pharmacy is ______ the bank.",pad="22px 38px"),gap=18).replace('class="en"','class="en" style="font-size:42px"')+'<p class="lead" style="margin-top:32px">Answers on the next slide. Comment yours first!</p>'),
10:("light",'<div class="kicker">Answers</div><div style="font-family:Serif;font-size:44px;line-height:1.45"><div>1. I\'m <b class="v">on</b> the train.</div><div>2. The children are <b class="v">at</b> school.</div><div>3. My brother lives <b class="v">in</b> Canada.</div><div>4. The pharmacy is <b class="v">opposite</b> the bank.</div></div><div class="card" style="margin-top:38px;background:var(--vert)!important;color:var(--creme);text-align:center;padding:36px"><div style="font-weight:700;letter-spacing:.16em;font-size:22px;color:var(--or)">REMEMBER THIS</div><div style="font-family:Serif;font-size:44px;line-height:1.35;margin-top:14px">Passenger: <span style="color:var(--or)">on</span> the bus<br>About the inside: <span style="color:var(--or)">in</span> the bus<br>Car, taxi: <span style="color:var(--or)">in</span></div></div><div style="display:flex;align-items:center;gap:30px;margin-top:34px"><img src="file:///tmp/nc/logo.png" style="width:130px"><div style="font-size:28px;line-height:1.45;color:#2A3B36"><b>Full lesson A1-017 + exercises:</b><br>link in bio · JG\'s Learning English</div></div>'),
11:("dark",'<div style="text-align:center"><img src="file:///tmp/nc/logo.png" style="width:250px"><div class="kicker" style="margin-top:44px">Don\'t miss the next one</div><h2>Follow &amp; <span class="hl">subscribe</span></h2><p class="lead" style="margin-top:30px">A new English lesson every day:<br>clear, short, for French speakers.</p><div class="card" style="margin-top:44px;font-size:36px;line-height:1.6">👍 Like · 💬 Comment your answers<br>🔔 <span class="hl"><b>Subscribe</b></span> for tomorrow\'s lesson</div><p style="margin-top:44px;font-size:28px">JG\'s Learning English. Clear English. For everyone.</p></div>'),
}
V={
1:["On the bus, or in the bus?","I'm, blank, the bus. I'm arriving at six.","Choose your answer. One form is the usual one, and the other is possible too."],
2:["The answer is: I'm on the bus.","You travel by bus, you are a passenger: on the bus is the usual form.","In the bus is not a mistake. We use it when we think about the inside.","It was raining, so we waited in the bus. Inside, not outside."],
3:["Now, keep one picture in mind: volume, surface, point.","In, for the inside of a space or an area: in the kitchen, in a box, in Belgium.","On, for a surface: on the table, on the wall, on page twelve.","At, for a point, or a place where you do something: at the door, at the bus stop, at school."],
4:["You are the passenger: which word do you need?","On the bus, on the train, on the plane.","But in the car, and in a taxi.","And for a bike: on my bike.","Be careful: on the car means on the roof!"],
5:["Where is it, compared with something else?","Under, next to, between, behind.","In front of, opposite, near, above."],
6:["Here is a false friend for French speakers.","There's a tree in front of my window.","The school is opposite the church. They are face to face, across the street.","And we say near the station, without of."],
7:["Learn these expressions as blocks.","At home, at work, in bed.","In the photo, on the left.","On the first floor, on the corner."],
8:["Here are three real mistakes.","Don't say: I live at Paris. Say: I live in Paris.","Don't say: I'm at the home. Say: I'm at home.","Don't say: near of the station. Say: near the station."],
9:["Now it's your turn. Complete the four sentences."],
10:["Here are the answers.","I'm on the train. The children are at school.","My brother lives in Canada. The pharmacy is opposite the bank.","Remember: as a passenger, on the bus. About the inside, in the bus."],
11:["Follow and subscribe for a new English lesson every day.","JG's Learning English. Clear English. For everyone."]}
