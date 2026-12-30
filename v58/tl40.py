TXT="""0 C dc12|1.9 C dc4|3.5 M hook|8.0 C he1|9.8 M day|15.4 C st2|18.7 M twice|23.6 C he13|26.3 C he9|29.4 C he14|32.4 I post1|41.4 C he11|44.5 C he4|47.0 I post2|51.0 M thirty|55.2 C he5|58.0 C he8|60.0 M detour|67.2 C he7|69.4 C ar5|71.3 I post3
77.4 M arab|83.9 C ar2|85.6 C ar7|87.1 M north|91.6 C rd5|92.8 C rd9|94.5 C rd4|95.4 C rd8|97.2 C br7@.6|98.8 C ar1|101.6 C he3|104.7 C he6|107.1 C ar3|109.3 C st1|111.1 M front|118.4 C br7|121.2 C br3|123.36 X khu|123.37 C br5|126.5 C br2|129.1 C br1|131.4 M shut|136.2 I closed|144.3 I open|147.6 M walk
156.1 C pu1|159.3 C pu2|162.4 C tr4|164.6 C br3|166.36 C sv5@7|168.6 C st4|170.3 C dc2|172.2 C tm3|174.9 C tm1|177.6 C tm4|182.4 C fl1|185.1 M train|195.2 C tm5|197.4 C tm7|199.6 C bo1|202.0 C tm6|204.4 C tm9
206.7 C br4|207.4 C br2|209.2 C br8|210.9 C rd9@2|213.6 C fl1@3|216.4 C tr2|219.0 C dc14|221.0 P k5|227.5 C dc9|229.8 C pz1|232.6 C pz2|234.9 C he2|237.2 C dc5|239.4 P k5b|241.8 M ways
245.2 C dc10|247.4 C dc11|250.2 C bv1|254.2 C bv2|259.3 C ad1|260.7 C ad3|262.8 C ad5|264.5 C ad6@1.3|266.6 C bv3|270.22 X bro|275.13 C bv4|278.4 M claims|288.0 C ad4|290.3 C bv2@4.5|292.6 C sh1|296.3 C sh2|299.2 M rom|304.4 C ad2|306.5 C sv4|311.0 C sv7
313.3 C dc13|315.0 C dc6|316.4 C sv3|319.4 C sv6|322.0 C sv1|325.4 C sv2|329.3 C pz3|331.4 M sev|338.4 C sv5|343.6 C he13@4|346.6 C he14@2|349.8 C tw1|352.6 C tw2|355.0 C zz1|357.0 M 22|361.8 C tw3|365.3 P sk|371.0 C he6@4|375.6 P sk2|378.1 C he2@6|381.0 P br|385.5 C he12|388.0 P br2|392.0 M same
399.8 C tu1|404.4 C ky1|407.0 C is1|409.88 X zel|409.9 C tu3|412.4 M 55|421.4 I stop|428.9 C kh2|431.4 C od1|434.2 C kh3|438.2 C ky2|441.7 C ky3|444.3 C is2|446.5 C ky4|449.0 C is3|451.2 C ky5|455.2 C st3|457.8 C dc7
460.2 M quiet|464.6 C dc3|467.3 C dc1|469.7 C pt1|472.2 C pt2|474.6 C pt5|477.0 C br5@.4|481.6 C br8|483.4 M 2301|490.3 M pont|495.0 C pt4|496.4 C pt7|498.2 C ar6@4|500.6 C sv6@4|502.6 C br1|504.2 C tm8|506.4 C bo2|508.4 C rd1|511.2 C rd3|512.4 C rd8|515.8 C ac1|517.9 C ac2|519.7 M chain|533.2 M chain2
540.1 C st4|542.2 C st2@3.4|545.0 C ad3@1.7|547.0 C dc4@4|550.5 C he4@5|553.2 C pq1|556.2 C pq3|558.7 C mk3|560.1 C mk1|564.0 C zp1|566.4 C zp3|568.6 C zp4|571.3 C pq4|574.0 C ar4|576.8 C he11@4|578.6 M night2|583.3 M jan|587.9 C tm4@5|592.6 C is4|595.5 C tu2|598.3 C zp2|600.5 C tu1@4
603.2 C ar6|608.0 I com1|612.0 I com2|619.6 C he3@4|621.5 C ar5@.5|623.6 C he15|626.1 C he5@4"""
SEC=[(55.2,'THE DETOUR'),(118.4,'THE FRONT DOOR'),(174.95,'THE TRAINS'),(207.4,'THE ARCH'),(245.3,'GRIFFIN’S CLAWS'),(313.4,'SEVASTOPOL'),(349.9,'FEBRUARY 2022'),(399.9,'THE LAST NIGHT'),(455.3,'48 HOURS'),(498.3,'IS IT CUT OFF?'),(574.1,'WHAT TO WATCH')]
LAB=[(167.3,170.0,'CUT OFF OR HOLDING ON?'),(367.0,370.9,'VITALII SKAKUN, 25'),(619.7,623.5,'CUT OFF OR HOLDING ON? COMMENT BELOW')]

import os
_d=os.path.dirname(os.path.abspath(__file__))+'/../nb40/'
if not os.path.exists(_d+'comment_izzy.png'):   # no real screenshots yet: footage and a plain label
    TXT=TXT.replace("608.0 I com1|612.0 I com2|","608.0 C sv7@2|612.0 C bo1@4|616.0 C he9|");LAB+=[(608.3,611.4,'@stephanjungen3569'),(614.6,619.4,'@powerslaveizzy')]
