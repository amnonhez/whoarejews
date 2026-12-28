"""Titles and descriptions for French, Portuguese, Italian, Greek, Japanese and Korean."""
N=['fr','pt','it','el','ja','ko']
LN=dict(fr='Français',pt='Português',it='Italiano',el='Ελληνικά',ja='日本語',ko='한국어')
LOC=dict(fr='fr_FR',pt='pt_BR',it='it_IT',el='el_GR',ja='ja_JP',ko='ko_KR')
HOME=dict(
fr=('Qui sont les Juifs ? Le judaïsme expliqué, sources à l’appui','Ce qu’est le judaïsme, qui sont les Juifs, comment on le devient et ce que disent les preuves sur les mythes courants. Avec des sources numérotées, vérifiables.'),
pt=('Quem são os judeus? O judaísmo explicado, com fontes','O que é o judaísmo, quem são os judeus, como alguém se torna judeu e o que as evidências dizem sobre mitos comuns. Com fontes numeradas que você pode conferir.'),
it=('Chi sono gli ebrei? L’ebraismo spiegato, con le fonti','Che cos’è l’ebraismo, chi sono gli ebrei, come si diventa ebrei e che cosa dicono le prove sui miti più comuni. Con fonti numerate che puoi controllare.'),
el=('Ποιοι είναι οι Εβραίοι; Ο ιουδαϊσμός με πηγές','Τι είναι ο ιουδαϊσμός, ποιοι είναι οι Εβραίοι, πώς εντάσσεται κανείς και τι λένε τα στοιχεία για κοινούς μύθους. Με αριθμημένες πηγές που μπορείτε να ελέγξετε.'),
ja=('ユダヤ人とは？ユダヤ教とは？出典つきで解説','ユダヤ教とは何か、ユダヤ人とは誰か、どうすれば加われるのか、よくある俗説について証拠は何を示すのか。番号つきの出典で確かめられます。'),
ko=('유대인은 누구인가? 유대교란? 출처와 함께 설명','유대교란 무엇이고 유대인은 누구인지, 어떻게 유대인이 되는지, 흔한 속설에 대해 증거가 무엇을 말하는지 설명합니다. 확인할 수 있는 번호 붙은 출처가 있습니다.'))
MORE=dict(fr='Les sujets, une page chacun',pt='Temas, uma página para cada',it='Temi, una pagina ciascuno',el='Θέματα, μία σελίδα για το καθένα',ja='テーマ別のページ',ko='주제별 페이지')
FULL=dict(fr='Le site complet',pt='O site completo',it='Il sito completo',el='Ολόκληρος ο ιστότοπος',ja='サイト全体',ko='전체 사이트')
SRCH=dict(fr='Sources',pt='Fontes',it='Fonti',el='Πηγές',ja='出典',ko='출처')
TOP={k:dict(zip(N,v.split('|'))) for k,v in (l.split('=',1) for l in '''who-are-the-jews=Qui sont les Juifs ? Peuple, chiffres et origines|Quem são os judeus? Povo, números e origens|Chi sono gli ebrei? Popolo, numeri e origini|Ποιοι είναι οι Εβραίοι; Λαός, αριθμοί και καταγωγή|ユダヤ人とは誰か。民族、人口、起源|유대인은 누구인가? 민족, 인구, 기원
what-is-judaism=Qu’est-ce que le judaïsme ? Croyances et idées clés|O que é o judaísmo? Crenças e ideias centrais|Che cos’è l’ebraismo? Credenze e idee centrali|Τι είναι ο ιουδαϊσμός; Πίστη και βασικές ιδέες|ユダヤ教とは何か。信仰と核となる考え|유대교란 무엇인가? 신앙과 핵심 생각
how-to-become-jewish=Comment devenir juif : la conversion étape par étape|Como se tornar judeu: a conversão passo a passo|Come si diventa ebrei: la conversione passo per passo|Πώς γίνεται κάποιος Εβραίος: η μεταστροφή βήμα βήμα|ユダヤ教に改宗するには。その手順|유대인이 되는 길: 개종의 단계
myths-about-jews=Les mythes sur les Juifs et ce que disent les preuves|Mitos sobre os judeus e o que dizem as evidências|Miti sugli ebrei e che cosa dicono le prove|Μύθοι για τους Εβραίους και τι λένε τα στοιχεία|ユダヤ人についての俗説と、証拠が示すこと|유대인에 대한 속설과 증거
holocaust-denial=Négation de la Shoah : comment on sait ce qui s’est passé|Negação do Holocausto: como sabemos o que aconteceu|Negazione della Shoah: come sappiamo che cosa accadde|Άρνηση του Ολοκαυτώματος: πώς ξέρουμε τι έγινε|ホロコースト否定論。何が起きたかはどう分かるのか|홀로코스트 부정: 무슨 일이 있었는지 어떻게 아는가
blood-libel=L’accusation de meurtre rituel : pourquoi elle est fausse|Libelo de sangue: o que é e por que é falso|L’accusa del sangue: che cos’è e perché è falsa|Η συκοφαντία του αίματος: τι είναι και γιατί είναι ψέμα|血の中傷とは。なぜ嘘なのか|피의 중상: 무엇이며 왜 거짓인가
protocols-of-the-elders-of-zion=Les Protocoles des Sages de Sion : histoire d’un faux|Os Protocolos dos Sábios de Sião: a história da falsificação|I Protocolli dei Savi di Sion: storia di un falso|Τα Πρωτόκολλα των Σοφών της Σιών: ιστορία μιας πλαστογραφίας|『シオン賢者の議定書』偽書の正体|시온 장로 의정서: 위조의 역사
rothschild-conspiracy-theory=La théorie du complot Rothschild : faits et légende|Os Rothschild: fatos e lenda|I Rothschild: fatti e leggenda|Η οικογένεια Ρότσιλντ: γεγονότα και θρύλος|ロスチャイルド陰謀論。事実と伝説|로스차일드 음모론: 사실과 전설
khazar-theory=Les Ashkénazes sont-ils des Khazars ? Ce que disent les preuves|Os asquenazes são cazares? O que dizem as evidências|Gli ashkenaziti sono khazari? Che cosa dicono le prove|Είναι οι Ασκεναζίτες Χάζαροι; Τι λένε τα στοιχεία|アシュケナジ系はハザール人か。証拠が示すこと|아슈케나지는 하자르인인가? 증거가 말하는 것
jews-from-arab-countries=Les Juifs des pays arabes : pourquoi près de 900 000 sont partis|Judeus dos países árabes: por que quase 900 mil partiram|Gli ebrei dei Paesi arabi: perché quasi 900.000 partirono|Εβραίοι από αραβικές χώρες: γιατί έφυγαν σχεδόν 900.000|アラブ諸国のユダヤ人。なぜ90万人近くが去ったのか|아랍 나라의 유대인: 왜 거의 90만 명이 떠났나
antisemitism-today=L’antisémitisme aujourd’hui : codes, symboles et vieux mythes|Antissemitismo hoje: códigos, símbolos e velhos mitos|L’antisemitismo oggi: codici, simboli e vecchi miti|Ο αντισημιτισμός σήμερα: κώδικες, σύμβολα, παλιοί μύθοι|今日の反ユダヤ主義。隠語、記号、古い俗説|오늘의 반유대주의: 암호, 상징, 옛 속설
why-are-jews-successful=Pourquoi des Juifs réussissent-ils ? Ce que montre la recherche|Por que há judeus de sucesso? O que mostram os estudos|Perché molti ebrei hanno successo? Che cosa mostrano gli studi|Γιατί διακρίνονται οι Εβραίοι; Τι δείχνει η έρευνα|ユダヤ人が活躍するのはなぜか。研究が示すこと|유대인은 왜 성공하나? 연구가 보여 주는 것
jewish-genetics=ADN juif : ce que disent les études génétiques|DNA judaico: o que dizem os estudos genéticos|DNA ebraico: che cosa dicono gli studi genetici|Εβραϊκό DNA: τι λένε οι γενετικές μελέτες|ユダヤ人のDNA。遺伝学が語る起源|유대인 DNA: 유전 연구가 말하는 기원
jewish-history=Histoire juive : 3 200 ans en bref|História judaica: 3.200 anos em resumo|Storia ebraica: 3200 anni in breve|Εβραϊκή ιστορία: 3.200 χρόνια με λίγα λόγια|ユダヤ史年表。3,200年を短く|유대 역사 연표: 3,200년을 짧게
jewish-holidays=Les fêtes juives et les étapes de la vie|Festas judaicas e ciclo da vida, explicados|Le feste ebraiche e le tappe della vita|Εβραϊκές γιορτές και σταθμοί της ζωής|ユダヤ教の祭りと人生の節目|유대교 명절과 삶의 단계
hebrew-calendar=Le calendrier hébraïque : fonctionnement et mois|O calendário hebraico: como funciona e seus meses|Il calendario ebraico: come funziona e i suoi mesi|Το εβραϊκό ημερολόγιο: πώς λειτουργεί και οι μήνες|ヘブライ暦。仕組みと月の名|히브리력: 작동 방식과 달 이름
bible-and-archaeology=La Bible hébraïque et l’archéologie : ce qu’on a trouvé|A Bíblia hebraica e a arqueologia: o que foi achado|La Bibbia ebraica e l’archeologia: che cosa è stato trovato|Η εβραϊκή Βίβλος και η αρχαιολογία: τι βρέθηκε|ヘブライ語聖書と考古学。何が見つかったか|히브리 성경과 고고학: 무엇이 나왔나
talmud-and-kabbalah=Que sont le Talmud et la Kabbale ?|O que são o Talmude e a Cabala?|Che cosa sono il Talmud e la Cabala?|Τι είναι το Ταλμούδ και η Καμπαλά;|タルムードとカバラとは|탈무드와 카발라란 무엇인가?
judaism-christianity-islam=Judaïsme, christianisme et islam : la racine commune|Judaísmo, cristianismo e islã: a raiz comum|Ebraismo, cristianesimo e islam: la radice comune|Ιουδαϊσμός, χριστιανισμός και ισλάμ: η κοινή ρίζα|ユダヤ教、キリスト教、イスラム教の共通の根|유대교, 그리스도교, 이슬람교의 공통 뿌리
judaism-and-racism=Que dit le judaïsme du racisme ?|O que o judaísmo diz sobre o racismo?|Che cosa dice l’ebraismo del razzismo?|Τι λέει ο ιουδαϊσμός για τον ρατσισμό;|ユダヤ教は人種差別をどう見るか|유대교는 인종차별을 어떻게 보는가?
about=À propos de ce site et de son auteur|Sobre este site e quem está por trás|Informazioni sul sito e su chi lo cura|Για τον ιστότοπο και ποιος είναι πίσω του|このサイトと運営者について|이 사이트와 운영자에 대하여
questions-about-judaism=Questions sur le judaïsme : Jésus, casher, messie|Perguntas sobre o judaísmo: Jesus, kosher, o messias|Domande sull’ebraismo: Gesù, kasher, il messia|Ερωτήσεις για τον ιουδαϊσμό: Ιησούς, κοσέρ, μεσσίας|ユダヤ教への質問。イエス、コーシャ、メシア|유대교에 대한 질문: 예수, 코셔, 메시아'''.split('\n'))}
DESC={'jewish-holidays':dict(
fr='Roch Hachana, Yom Kippour, Souccot, Hanoucca, Pourim, Pessah et les autres, et les moments qui marquent une vie juive, en quelques lignes simples.',
pt='Rosh Hashaná, Yom Kipur, Sucot, Chanucá, Purim, Pessach e outras, e os momentos que marcam uma vida judaica, em poucas linhas simples.',
it='Rosh Hashanà, Yom Kippur, Sukkot, Hanukkà, Purim, Pesach e altre, e i momenti che segnano una vita ebraica, in poche righe semplici.',
el='Ρος Ασανά, Γιομ Κιπούρ, Σουκότ, Χανουκά, Πουρίμ, Πέσαχ και άλλες, και οι στιγμές που σημαδεύουν μια εβραϊκή ζωή, σε λίγες απλές γραμμές.',
ja='ローシュ・ハシャナ、ヨム・キプール、スコット、ハヌカ、プリム、過越祭など、そしてユダヤ人の人生の節目を、短く分かりやすく。',
ko='로시 하샤나, 욤 키푸르, 수코트, 하누카, 푸림, 유월절 등과 유대인의 삶을 이루는 순간들을 짧고 쉽게 설명합니다.'),
'questions-about-judaism':dict(
fr='Des réponses courtes et directes : le porc, Jésus, paradis et enfer, le messie, le sionisme, les mariages mixtes, les femmes rabbins, visiter une synagogue.',
pt='Respostas curtas e diretas: carne de porco, Jesus, céu e inferno, o messias, sionismo, casamento misto, mulheres rabinas e como visitar uma sinagoga.',
it='Risposte brevi e dirette: il maiale, Gesù, paradiso e inferno, il messia, il sionismo, i matrimoni misti, le donne rabbino, visitare una sinagoga.',
el='Σύντομες, ευθείες απαντήσεις: χοιρινό, Ιησούς, παράδεισος και κόλαση, μεσσίας, σιωνισμός, μικτοί γάμοι, γυναίκες ραβίνοι, επίσκεψη σε συναγωγή.',
ja='豚肉、イエス、天国と地獄、メシア、シオニズム、異宗婚、女性ラビ、シナゴーグの訪ね方。短く率直に答えます。',
ko='돼지고기, 예수, 천국과 지옥, 메시아, 시온주의, 비유대인과의 결혼, 여성 랍비, 회당 방문법까지 짧고 솔직하게 답합니다.')}
