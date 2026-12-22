# -*- coding: utf-8 -*-
"""fifty places + a written clue for each -> figyer.h (UTF-8 part of figur.src.c)"""
import json
Y=json.load(open('../mahalle/yerler.json',encoding='utf8'))
C='''East Beach'te, dikenli bitkilerin arasında, duvarın dibinde.
Willowfield'da, tuğla binanın en karanlık köşesinde.
Santa Maria Beach iskelesinde, lacivert kulübenin yanında, tahtaların üstünde.
Mulholland Intersection'da, uzun merdivenli büyük binanın basamaklarında.
Verona Beach'te, iki bina arasındaki beton avluda, mavi kapının karşısında.
Jefferson'daki kilisenin yan duvarında, mor yazının köşesinde.
Rodeo'da, saçağın altındaki uzun camlı cephenin önünde.
El Corona'da, mavi ahşap evin tuğla verandasında, yeşil kapının yanında.
Mulholland'da, havuzlu villanın bahçesinde, üç pencereli küçük evin önünde.
Las Colinas'ta, ahşap çitle ev arasındaki dar geçitte.
Montgomery'de, tuğla dükkânların arasındaki dar aralıkta.
The Panopticon'da, eski ahşap kulübenin arkasında, sundurmanın yanında.
Palomino Creek'te, gri evin arka bahçesinde, turuncu çitin yanında.
Angel Pine'da, büyük sandıkların önünde, kırmızı çöp kutusunun karşısında.
Flint County'de, çamların altındaki kütük kulübenin penceresi altında.
Flint County'nin güney kıyısında, kırmızı barakanın yanındaki yosunlu duvarda.
Flint Intersection'da, otoyol tabelasının yanındaki beton duvarın dibinde.
Red County'de, büyük ağacın altındaki alçak çiftlik evinin önünde.
Montgomery Intersection'da, köprünün altındaki toprak yolda.
The Panopticon'daki kereste deposunda, odun yığınlarının arasında.
Calton Heights'ta, arka sokakların en karanlık köşesinde.
Doherty'de, sarmaşıklı taş duvarların arasındaki boş arsada.
Santa Flora'da, evlerin arasındaki çakıllı arka avluda.
Avispa Country Club'ın yanında, camlı girişin önündeki taş zeminde.
Easter Bay Airport'ta, yüksek duvarların dibindeki gölgede.
Foster Valley'de, camlı terastaki masaların yanında.
San Fierro'da Downtown'da, yeşil ışıklı geçitte, asansör kapısının yanında.
Doherty'de, eski fırının avlusunda, paslı kapının yanında.
City Hall binasının kenarında, çimlerin köşesinde.
Garcia'da, burgercinin yan duvarında, sarı bordürün içinde.
Fort Carson'da, tel örgünün dibinde, kuru ağacın yanında.
Bayside'da, yeşil çöp konteynerlerinin yanında, arka kapının önünde.
Sherman Dam'de, heykelin önünde, yol korkuluğunun yanında.
Valle Ocultado'daki eski benzinlikte, dükkânın köşesinde.
El Quebrados'ta, beyaz ahşap binanın arka duvarında.
El Castillo del Diablo'da, yılan çiftliğinin boş kafesinin önünde.
Bone County'de, direklerin altındaki uzun beyaz karavanın yanında.
Arco del Oeste'nin tepesinde, yıkık ahşap kulübenin içinde.
Bayside Marina'da, uzun taş deponun yan duvarında.
Tierra Robada'da, çölün ortasındaki yalnız karavanın kapısında.
Roca Escalante'de, bankanın yer altı garajında, çelik kapının yanında.
Royal Casino'nun önünde, kırmızı çiçeklerin karşısında.
Blackfield'da, yol seviyesinin altındaki gri çift kapının önünde.
Prickle Pine'da, sarı garajlı taş evin girişinde.
Rockshore West'te, yeşil evle beton duvar arasındaki yolda.
Redsands East'te, motelin giriş katındaki karanlık koridorda.
Spinybed'de, iki dükkân arasındaki sarı bordürlü geçitte.
Prickle Pine'da, gri garajlı evin kemerli kapısının yanında.
K.A.C.C. Military Fuels'ta, kapalı deponun karanlık köşesinde.
The Four Dragons Casino'nun kırmızı halısında, camlı kapıların önünde.'''.split('\n')
assert len(C)==50==len(Y); Z={'LS':0,'KIR':1,'SF':2,'COL':3,'LV':4}
o=[]
for i,(y,c) in enumerate(zip(Y,C)): assert Z[y['reg']]==i//10; o.append('    {%.2ff,%.2ff,%.2ff,%d,"%s"}'%(y['x'],y['y'],y['gz'],round(y['h']),c))
open('figyer.inc','w',encoding='utf8').write(',\n'.join(o)); print(max(len(c) for c in C))
