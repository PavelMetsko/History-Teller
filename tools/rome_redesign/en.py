from content import catalog,data
en={'chapter.rome_redesign.title':'Ancient Rome — Redesign','chapter.rome_redesign.subtitle':'From the founding to the fall of Alba','act.rome_redesign.1':'Legends of the Roman kings'}
for k,n in zip(data['cast'],'Romulus|Remus|Fugitive|Sabine woman|Titus Tatius|Tarpeia|Guard|Numa|Soldier|Tullus|Horatius|Curiatius|Sister|Mettius|Alban woman|Elder|Father'.split('|')):en['char.rr_'+k]=n
for k,n,a in zip([*data['places'],'claim','wrath','guest','arms','first'],'Palatine|Aventine|Wall|Gate|Games|Camp|Palace|Battlefield|Treasure|Citadel|Between lines|Temple|Council|Duel|Road|Loom|Homecoming|Trial|Alba|Rome|Dispute|Revenge|Guests|Arms|Clash'.split('|'),'found|look for signs|jump|open|invite|muster|share power|fight|bargain|pay|intervene|close the doors|elect|defeat|run|give|return|appeal|destroy|resettle|challenge|punish|arrive|lay down arms|engage'.split('|')):
 en['scene.rr_'+k]=n;en['scene.rr_'+k+'.action']=a
rows="""A sign in the sky|Remus sees the birds first, but Romulus challenges him|The twins want to found a city beside the Tiber. They ask the gods which brother should name it.|Remus watches from the Aventine. Romulus takes the Palatine. Bring them together to argue.|Remus sees six vultures first.|Romulus counts twelve.|Does timing matter more than numbers?|Each camp claimed the throne for its champion. The dispute divided the founders.|Romans later observed birds before important decisions. They called this practice taking the auspices.|Tradition puts the founding on 21 April 753 BC.|How high is the first wall?
The price of a wall|Remus crosses the boundary and Romulus becomes sole king|Romulus is building on the Palatine. Remus plans to mock his brother by clearing the wall in one leap.|Start on the hill. Bring both brothers to the wall before revenge.|Romulus marks out the city.|Remus laughs and jumps.|Romulus kills his brother.|One version says Romulus killed Remus for crossing the wall.|The story explains why Rome had one founder as king and why its boundary was sacred.|Livy also reports that Remus died in a general brawl.|Who will live inside the walls?
City of runaways|Welcome a fugitive and form the first senate|The new city needs inhabitants. Some people nearby cannot return home.|Open the gate. Meet the fugitive on the road and bring the elder to the council.|Romulus offers refuge.|More people follow the fugitive.|The king selects a hundred elders.|Romulus offered asylum between the two summits of the Capitoline. Free people and runaway slaves came.|Rome gained inhabitants and a council of elders. Romans traced patrician families back to these fathers.|Senate is related to the Latin word senex, meaning old man.|The neighbours refuse marriage alliances.
A trap at the games|Turn the festival into a cause for Tatius to march|After their neighbours refuse marriage alliances, the Romans invite families to a festival. Romulus has a secret plan.|A Sabine woman arrives as a guest. After the games Tatius must hear her story in camp.|Sabine families arrive.|At a signal Romans abduct the women.|Tatius raises an army.|The Romans seized young women while the guests watched the games.|The abductions led to wars. The Sabine king Tatius set his sights on the Roman citadel.|The festival of Consus was associated with horse races.|Who can open the gates?
On the left arm|Let Tatius enter at the cost of Tarpeia’s life|Tarpeia sees the golden armlets on the Sabines. Their king wants a way inside.|Make a bargain over gold. Payment comes after the gate opens.|Tarpeia points to the gold.|She opens the gate.|The soldiers bury her under shields.|Tarpeia asked for what the men wore on their left arms. They threw their shields at her.|The Sabines occupied the citadel. The armies would fight in the valley below.|Another version says Tarpeia wanted to disarm the enemy.|Who will stand between the armies?
Between two armies|Stop the battle and make Tatius a joint ruler|The abducted women now have children. Their fathers and husbands face each other in battle.|Start with both kings. Bring the Sabine woman to Tatius between the lines.|The armies clash.|The women plead for peace.|Two kings will rule one people.|The Sabine women asked the men to spare their relatives.|The rivals joined in one community under Romulus and Tatius. The story explained Rome’s Sabine ancestry.|Livy relates that thirty Roman divisions were named after the women.|Can Rome live in peace?
The doors of Janus|Elect Numa and close the doors of Janus|After Romulus disappears, Rome seeks a just king. Numa is a Sabine.|Choose Numa in council. Have a soldier lay down his arms before him. Numa finishes alone.|Rome elects Numa.|A soldier puts away his sword.|Numa closes the doors.|The second king made peace and arranged a calendar of rituals.|Open doors at Janus’ shrine meant war. Later generations rarely saw them closed.|Numa came from the Sabine town of Cures.|Six brothers will decide the fate of two cities.
One against three|Separate the Curiatii and let Horatius win|Under Tullus, Rome and Alba agree to send two sets of triplets to fight. Red represents Rome and blue Alba. The loser must submit.|Start with both families. Only Horatius should run down the road.|Two Romans fall. All three Albans are wounded.|The pursuers run at different speeds.|Horatius defeats them one at a time.|The surviving Roman ran to separate his wounded enemies and turned to fight them singly.|Alba had to submit and send troops to help Rome.|Both sets of brothers were said to be triplets.|One victim was engaged to the victor’s sister.
A familiar star|The sister recognises the cloak and Horatius is acquitted|Before the fight, Horatius’ sister weaves a cloak for her Alban fiancé. He will face her brothers.|The couple meets at the loom, the siblings at the gate and father and son in court.|She gives her fiancé the cloak.|She recognises it and weeps. Her brother kills her.|Their father pleads for his son.|Horatius killed his sister for mourning an enemy. He was sentenced to death.|The people acquitted him on appeal. The tale became a precedent for the right to appeal to the people.|Livy mentions the handmade cloak. The star is our addition.|Will Alba keep its promise?
The last day of Alba|Show the betrayal and the resettlement of the Albans|Mettius must support Tullus but wants to see who is winning first.|Mettius deserts Tullus. The king expels the woman from Alba and she finds a home in Rome.|Mettius retreats to the hills.|Tullus orders Alba destroyed.|The survivors enter Rome.|Tullus claimed he had ordered the retreat. His army held and won. He executed Mettius.|The inhabitants were forced to Rome. Noble families joined the senate. The Caelian Hill became home to newcomers.|Livy lists the Julii, the family of Julius Caesar, among these Alban families.|Why would a city on the Tiber need a seaport?"""
for i,row in enumerate(rows.splitlines()):
 d=dict(zip('title goal intro hint shot0 shot1 shot2 outcome legacy extra next'.split(),row.split('|')))
 d['period']='753 BC by tradition' if i<2 else '8th century BC' if i<6 else '8th–7th century BC' if i==6 else '7th century BC'
 d['intro']=d['period']+' · Legend\n\n'+d['intro']
 d['source']='Livy, History of Rome, I, '+data['levels'][i][2]
 d['fact']='What happened?\n{outcome}\n\nWhat changed?\n{legacy}\n\nDid you know?\n{extra}\n\n{next}'.format(**d)
 en.update({f'level.rr_{i+1}.'+k:v for k,v in d.items()})
catalog('en',en)

import alba
alba.build()

import founding
founding.build()

import feedback
feedback.build()

import refuge
refuge.build()

import sabines
sabines.build()

import kings
kings.build()
