# -*- coding: utf-8 -*-
"""《现代西班牙语》第一册辅助学习模块 v2 —— 纸本教材风 UI + 多课生成器
生成：xiandai.html（课程索引） + xiandai-1/2/3.html（单课页面）
本地版，未部署。素材：教材 PDF 视觉提取 + 课后答案 docx。
"""
import json
from datetime import datetime
BUILD = datetime.now().strftime("%Y%m%d-%H%M")
R = "/Users/kangzhongqi/Desktop/travel-tracker-pages"

# ============ UNIDAD 1 ============
U1 = {
 "n": 1, "unit": "UNIDAD 1 · 第一课", "title": "¡Hola! 问候与自我介绍",
 "funciones": ["问候", "自我介绍", "介绍他人"],
 "textos": [
  {"no": "1-1", "title": "¿Cómo te llamas?", "actors": ["Ana", "Paco", "Susana", "Tomás"], "lines": [
    ["Ana", "Hola, buenos días.", "你好，早上好。"],
    ["Paco", "Buenos días. Yo soy Paco. Y tú, ¿cómo te llamas?", "早上好。我是帕科。你呢，你叫什么名字？"],
    ["Ana", "Yo me llamo Ana. Ellos son mis amigos. Ella se llama Susana y él se llama Tomás.", "我叫安娜。这几位是我的朋友。她叫苏珊娜，他叫托马斯。"],
    ["Paco", "¿Son ustedes españoles?", "你们是西班牙人吗？"],
    ["Ana", "Yo soy española, Susana es cubana y Tomás, chileno.", "我是西班牙人，苏珊娜是古巴人，托马斯是智利人。"],
    ["Paco", "Encantado de conocerlos.", "很高兴认识各位。"],
    ["Ana", "Mucho gusto. ¿Es usted profesor?", "幸会。您是老师吗？"],
    ["Paco", "Sí, soy profesor de chino.", "是的，我是中文老师。"],
    ["Ana", "Ah, usted es nuestro profesor de chino. Entonces, somos sus alumnos.", "啊，原来您就是我们的中文老师。那我们就是您的学生了。"]]},
  {"no": "1-2", "title": "¿Quién es el chico?", "actors": ["Ana", "Li Meilan"], "intro": "Ana y Li Meilan son amigas. Ana es mexicana y Li Meilan es china. Las dos son estudiantes.", "introZh": "安娜和李梅兰是朋友。安娜是墨西哥人，李梅兰是中国人。两人都是学生。", "lines": [
    ["Ana", "Meilan, ¿eres amiga de esos jóvenes?", "梅兰，你是那些年轻人的朋友吗？"],
    ["Li", "Sí, soy amiga de ellos.", "是的，我是他们的朋友。"],
    ["Ana", "¿Quién es ese chico? ¿Se llama Manolo?", "那个小伙子是谁？他叫马诺罗吗？"],
    ["Li", "Sí, él se llama Manolo.", "是的，他叫马诺罗。"],
    ["Ana", "¿Es cubano?", "他是古巴人吗？"],
    ["Li", "No, no es cubano. Es panameño.", "不，他不是古巴人。他是巴拿马人。"],
    ["Ana", "¿No se llama Elena esa chica?", "那个姑娘不是叫艾蕾娜吗？"],
    ["Li", "No, no se llama Elena. Ella es Susana.", "不，她不叫艾蕾娜。她是苏珊娜。"],
    ["Ana", "¿Son novios?", "他们是情侣吗？"],
    ["Li", "¿Quiénes? ¿Elena y Manolo? ¡Qué va! Solo son amigos.", "谁？艾蕾娜和马诺罗？哪里的话！他们只是朋友。"]]}],
 "vocab": [["cómo","adv.","怎么"],["llamarse","prnl.","叫……名字"],["te llamas","","你叫"],["hola","interj.","你好"],["bueno, na","adj.","好"],["día","m.","天（阳性，a 结尾例外）"],["buenos días","","早上好"],["yo","pron.","我"],["ser","v. cop.","是（系动词）"],["soy","","我是"],["y","conj.","和，与"],["tú","pron.","你"],["me llamo","","我叫"],["ellos","pron.","他们"],["son","","他（她）们是；你们（礼貌式）"],["mi","adj.","我的"],["amigo, ga","m., f.","朋友"],["ella","pron.","她，它"],["se llama","","他（她，您）叫"],["él","pron.","他"],["ustedes","pron.","你们（礼貌式）"],["español, la","m., f.","西班牙人"],["cubano, na","m., f.","古巴人"],["chileno, na","m., f.","智利人"],["encantado, da","p. p.","很高兴……"],["de","prep.","表所属、来源等"],["conocer","tr.","认识，了解"],["los, las","pron.","第三人称复数宾格代词"],["mucho gusto","","很高兴（认识你/您）"],["es","","您（他，她，它）是"],["usted","pron.","您"],["profesor, ra","m., f.","教师"],["sí","adv.","是的，对"],["chino","m.","汉语，中文"],["ah","interj.","啊"],["nuestro, tra","adj.","我们的"],["entonces","adv.","那么"],["somos","","我们是"],["su","adj.","您（诸位/他/她）的"],["alumno, na","m., f.","学生"],["quién, es","pron.","谁，哪几位"],["el","art.","单数阳性定冠词"],["chico, ca","m., f.","小伙子；小姑娘"],["mexicano, na","m., f.","墨西哥人"],["chino, na","m., f.","中国人"],["las","art.","复数阴性定冠词"],["dos","num.","二，两个"],["estudiante","m., f.","学生"],["eres","","你是"],["esos, as","adj.","那些"],["joven","m., f.","青年人"],["ellos, llas","pron.","他们，她们，它们"],["ese, sa","adj.","那个"],["no","adv.","不，不是"],["panameño, ña","m., f.","巴拿马人"],["novio, via","m., f.","情侣"],["¡Qué va!","","不是！哪里！"],["solo","adv.","只是"]],
 "gramatica": [
  {"t": "普通名词与专有名词", "body": "西语名词分两大类。普通名词指称某一类人、事物、物质或抽象概念（estudiante、día、gusto）；专有名词指称个别的人、地方、机构（Susana、Beijing、la Tierra）。专有名词首字母必须大写。"},
  {"t": "名词的数 (I)", "body": "以元音结尾的名词直接加 -s 变复数：alumno→alumnos、chileno→chilenos、amigo→amigos。复数须与冠词、形容词保持性数一致（los amigos、las alumnas）。"},
  {"t": "名词的性", "body": "多按词尾判断：-o 多为阳性（piso、lazo），-a 多为阴性（sopa、silla、mesa）——例外常见，如 día（天）阳性。指人名词按性别：alumno/alumna；辅音结尾阳性加 -a 变阴性：profesor→profesora、español→española。阳性复数可指全男或男女混合，阴性复数只指女性。"},
  {"t": "主格人称代词", "body": "yo 我 / tú 你 / él 他、ella 她、usted 您 / nosotros(as) 我们 / vosotros(as) 你们 / ellos(ellas)、ustedes 诸位。要点：① usted/ustedes 是第二人称礼貌式，拉美只用 ustedes；② tú 和 él 书写必须带重音符号；③ 动词已含人称信息，主语代词常可省略。"},
  {"t": "系动词 SER 的陈述式现在时", "body": "yo soy / tú eres / él·ella·usted es / nosotros(as) somos / vosotros(as) sois / ellos(ellas)·ustedes son。现西教学要求此表练到对话中脱口而出：Yo soy Paco. ¿Eres estudiante? Somos amigos."}],
 "fonetica": [
  {"t": "五个元音", "body": "a [a]：嘴半开，舌平放，近「阿」但开口稍小；e [e]：双唇向两侧咧，勿发成英语 a 或「唉」；i [i]：舌面抬起贴近硬腭，勿发成「依」；o [o]、u [u]：圆唇。西语元音只有五个且发音始终如一。"},
  {"t": "辅音 l / m / n / p / s / t", "body": "l [l] 舌尖抵上齿龈；m [m] 双唇鼻音；n [n] 齿龈鼻音；p [p] 双唇塞音不吐气（勿成「怕」）；s [s] 词尾弱短勿拖成「斯」，浊辅音前浊化为 [z]（mismo）；t [t] 舌尖抵上齿背不吐气。"},
  {"t": "分音节规则 (I)", "body": "元音是音节基础：一个词有几个元音就有几个音节。① 元音自成音节：A-na、e-lla；② 元音+辅音共成音节：tú、ser、son；③ 辅音在两元音间归后：a-mi-go、e-sa。ll（elle）算一个辅音：e-lla。"},
  {"t": "词与词的连读", "body": "连音三种：元音+元音（Yo me llamo Ana）；辅音+元音（Somo-s sus alumnos）；辅音+辅音（Ello-s son mis amigos）。朗读词间不停顿，一气呵成。"}],
 "ejercicios": [
  {"type": "plural", "title": "练习一 · 写出复数形式", "items": [["amigo","amigos"],["chileno","chilenos"],["chino","chinos"],["chico","chicos"],["estudiante","estudiantes"],["mexicano","mexicanos"],["novio","novios"],["alumno","alumnos"]]},
  {"type": "syllable", "title": "练习二 · 划分音节", "items": [["tú","tú"],["me","me"],["Ana","A-na"],["Paco","Pa-co"],["Susana","Su-sa-na"],["ella","e-lla"],["llama","lla-ma"],["Tomás","To-más"],["Manolo","Ma-no-lo"],["Pepe","Pe-pe"],["no","no"],["tomate","to-ma-te"]]},
  {"type": "blank", "title": "练习三 · 情景对话填空", "dialog": [
    ["Elena:", "¿Cómo ______ ?", "se llama"],
    ["Pepe:", "Me llamo Pepe. ¿Y usted?", ""],
    ["Elena:", "Me llamo Elena. ¿ ______ usted profesor?", "Es"],
    ["Pepe:", "No. ______ estudiante. ¿Es usted ______ ?", "Soy|chilena"],
    ["Elena:", "No. No soy chilena. Soy ______ .", "cubana"]]},
  {"type": "blank", "title": "练习四 · 括号词变形填空", "dialog": [
    ["Ana:", "¿Eres (chilena) ?", "chilena"],
    ["Emma:", "Sí. Soy (chilena) .", "chilena"],
    ["Ana:", "Y Paco y Manolo, son también (chileno) ?", "chilenos"],
    ["Emma:", "Bueno, Paco es (chileno) , y Manolo es (panameño) .", "chileno|panameño"],
    ["Ana:", "¿Son ellos tus (amigo) ?", "amigos"],
    ["Emma:", "Sí. Somos (amigo) .", "amigos"]]},
  {"type": "oral", "title": "练习五 · 口头完成对话（参考答案）", "qa": [
    ["□ Hola, buenos días.", "■ Buenos días. ¿Cómo te llamas?"],
    ["□ Me llamo Manolo. ¿Eres Paco?", "■ Sí, soy Paco. Encantado."],
    ["□ Ana, ¿quiénes son esos chicos?", "■ Son Manolo, Susana y Wang Fang."],
    ["□ ¿Son estudiantes?", "■ Sí, Manolo y Susana son estudiantes. Pero Wang es profesora."],
    ["□ Y ella, ¿es china?", "■ Sí, ella es china. Manolo y Susana son mexicanos."],
    ["□ ¿Son novios?", "■ ¡Qué va! Son solo amigos."]]}]
}

# ============ UNIDAD 2 ============
U2 = {
 "n": 2, "unit": "UNIDAD 2 · 第二课", "title": "问候与近况 · ¿Cómo estás?",
 "funciones": ["问候", "个人信息：国籍、职业", "评论"],
 "textos": [
  {"no": "2-1", "title": "¿Cómo estás?", "actors": ["Mario", "Ramírez", "Carmen", "Fernando"], "intro": "Mario, Carmen y Fernando son tres chicos latinoamericanos. Mario es mexicano, Carmen es argentina y Fernando es de Cuba. Él es el novio de la chica. Los tres son estudiantes. Su profesor se llama Carlos Ramírez.", "introZh": "马里奥、卡门和费尔南多是三个拉美青年。马里奥是墨西哥人，卡门是阿根廷人，费尔南多是古巴人。他是那位姑娘的男朋友。三人都是学生。他们的老师叫卡洛斯·拉米雷斯。", "lines": [
    ["Mario", "Buenas tardes, profesor Ramírez.", "下午好，拉米雷斯老师。"],
    ["Ramírez", "Buenas tardes, Mario. ¿Cómo estás?", "下午好，马里奥。你好吗？"],
    ["Fernando", "Bien, gracias. Le presento a mis amigos: Carmen y Fernando.", "很好，谢谢。我向您介绍我的朋友们：卡门和费尔南多。"],
    ["Ramírez", "Mucho gusto.", "幸会。"],
    ["Mario", "Mucho gusto.", "幸会。"],
    ["Carmen", "Encantada.", "幸会。"],
    ["Ramírez", "¿De dónde son ustedes? ¿Son también mexicanos?", "各位是哪里人？也是墨西哥人吗？"],
    ["Fernando", "No, Carmen es argentina y yo soy de Cuba. Los tres somos latinoamericanos. Pero ahora estamos en China. Estudiamos chino. Profesor, ¿es usted también latinoamericano?", "不，卡门是阿根廷人，我是古巴人。我们三个都是拉美人。但现在我们在中国学汉语。老师，您也是拉美人吗？"],
    ["Ramírez", "No, soy español. Enseño nuestra lengua en una universidad de este país. Pero también enseño chino a los hispanohablantes.", "不，我是西班牙人。我在这个国家的一所大学教我们的语言，不过我也教以西语为母语的人汉语。"]]},
  {"no": "2-2", "title": "Ocupados, pero contentos", "actors": [], "mono": "Víctor, Pablo y Pilar son latinoamericanos. Yo soy china. Los cuatro somos amigos. Ahora estamos en Alemania. Somos estudiantes. Estudiamos alemán. Tenemos muchas clases todos los días y estamos siempre muy ocupados, pero contentos. ¿Me preguntas quién es nuestro profesor? Pues tenemos varios: tres hombres y cuatro mujeres. Cada uno se encarga de una asignatura: lectura, gramática, conversación y muchas otras cosas. ¿Cómo son ellos? Pues todos trabajan mucho. Son muy buenos profesores.", "monoZh": "维克多、巴布罗和比拉尔是拉美人。我是中国人。我们四个是朋友。现在我们在德国，都是学生，学德语。每天我们有很多课，总是很忙，但很高兴。你问我我们的老师是谁？嗯，我们有好几位：三男四女。每人负责一门课：阅读、语法、会话等等。他们怎么样呢？嗯，他们都很努力工作，都是非常好的老师。"}],
 "vocab": [["estar","v. cop.","在，处于……状况"],["tres","num.","三"],["latinoamericano, na","adj.-s.","拉美的；拉美人"],["argentino, na","m., f.","阿根廷人"],["Cuba","","古巴"],["los","art.","复数阳性定冠词"],["tarde","f.","下午"],["bien","adv.","好"],["gracias","f. pl.","谢谢"],["le","pron.","第三人称单数与格代词"],["presentar","tr.","介绍"],["dónde","adv.","（在）哪里"],["también","adv.","同样，也"],["pero","conj.","但是"],["ahora","adv.","现在"],["China","","中国"],["enseñar","tr.","教，授课"],["lengua","f.","语言"],["en","prep.","在……里（上）"],["uno, na","art.","一个"],["universidad","f.","大学"],["este, ta","adj.","这个"],["país","m.","国家"],["hispanohablante","m., f.","以西语为母语的人"],["ocupado, da","adj.","忙碌的"],["contento, ta","adj.","高兴的"],["cuatro","num.","四"],["Alemania","","德国"],["estudiar","tr./intr.","学习"],["alemán","m.","德语"],["tener","tr.","有"],["mucho, cha","adj.","很多的"],["clase","f.","（一节）课"],["todo, da","adj.","所有的"],["siempre","adv.","总是"],["muy","adv.","很"],["me","pron.","我（宾格与与格）"],["preguntar","tr.","提问"],["pues","conj.","嗯，是这样"],["vario, ria","adj.","几个"],["hombre","m.","男人"],["mujer","f.","女人"],["cada","adj.","每一个"],["encargarse","prnl.","担任，承担"],["asignatura","f.","课程"],["lectura","f.","阅读"],["gramática","f.","语法"],["conversación","f.","会话"],["otro, tra","adj.","其他的"],["cosa","f.","事情"],["trabajar","tr./intr.","工作"]],
 "gramatica": [
  {"t": "第一变位规则动词（-ar）现在时", "body": "去掉词尾 -ar，按人称加词尾：-o / -as / -a / -amos / -áis / -an。hablar: hablo, hablas, habla, hablamos, habláis, hablan；cantar、estudiar 同理。注意 vosotros 词尾重音固定在 á 上。"},
  {"t": "不规则动词 ESTAR 现在时", "body": "estoy / estás / está / estamos / estáis / están。核心义：处于某地或临时状态（¿Dónde estás? — Estoy en la clase.）。所有人称带重音符号，单独记忆。"},
  {"t": "不规则动词 TENER 现在时", "body": "tengo / tienes / tiene / tenemos / tenéis / tienen。词根元音交替：tú、él、ellos 的 e→ie；yo 有特殊词尾 g（tengo）；nosotros/vosotros 保留原 e。Tengo un libro de español. ¿Tienes pluma?"},
  {"t": "名词的数 (II)", "body": "完整规则：① 元音结尾加 -s（casa→casas）；② 辅音结尾加 -es（universidad→universidades、inglés→ingleses）；③ z 结尾 z→c 加 es（lápiz→lápices、pez→peces）；④ 复数后重音偏离须补符号（joven→jóvenes、examen→exámenes）。"},
  {"t": "定冠词与介词 DE / EN", "body": "定冠词表：el / los（阳）、la / las（阴）。阴性单数以重读 a/ha 开头时单数用 el（el agua），复数仍 las（las aguas）。DE 三用法：所属（el libro de Pedro）、来源（Soy de China）、固定搭配（de nada 不客气）。EN 两用法：地点（Estoy en la oficina）、所用语言（¿Hablas en español?）"}],
 "fonetica": [
  {"t": "清浊音与塞擦音之分", "body": "清音声带不振动（p、t、c 等），浊音振动（b、d、g 等）；塞音气流爆破而出（p、b、t、d、k、g），擦音气流从缝隙通过（s、f、j 等）。听辨清浊是本课语音重点。"},
  {"t": "辅音 c / q / ch / d / b / v / r", "body": "c 在 a、o、u 前发 [k]（casa、cubo），在 e、i 前发 [θ]（西班牙）或 [s]（拉美）；qu + e/i 发 [k]（quien、aquí）；ch 发 [tʃ]（chico、mucho）；d 词首塞音、词间擦音；b/v 同音 [b]，词间擦化；r 单击舌尖一次，rr 颤动多次。"},
  {"t": "二重元音 ia / ie / ue", "body": "二重元音=弱元音(i/u)+强元音(a/e/o)同属一个音节：ia（familia、Estudia）、ie（bien、siempre）、ue（bueno、nuestro）。二重元音算一个音节，分音节时不可拆开。"},
  {"t": "单词的重音 (I)", "body": "规则：① 以元音结尾的词，重音落在倒数第二个音节（me-sa、ha-BLAN）；② 以辅音结尾（-n、-s 除外）重音落在最后一个音节（pro-fe-SOR、u-ni-ver-si-DAD）；③ 违反上述规则须写重音符号（Tomás、está）。"}],
 "ejercicios": [
  {"type": "syllable", "title": "练习一 · 划分音节", "items": [["Carmen","Car-men"],["chico","chi-co"],["Carlos","Car-los"],["buenos","bue-nos"],["tarde","tar-de"],["mucho","mu-cho"],["Cuba","Cu-ba"],["también","tam-bién"],["estamos","es-ta-mos"],["ocupado","o-cu-pa-do"],["contento","con-ten-to"],["quién","quién"]]},
  {"type": "blank", "title": "练习二 · 情景对话填空", "dialog": [
    ["—", "Buenas ______ . Es usted Mario González.", "tardes"],
    ["—", "Buenas tardes. Sí, ______ Mario González.", "soy"],
    ["—", "¿ ______ usted profesor?", "Es"],
    ["—", "No, no ______ profesor. ______ estudiante.", "soy|Soy"],
    ["—", "¿ ______ es ese señor?", "Quién"],
    ["—", "Es Fernando Ramírez.", ""],
    ["—", "¿Nuestro profesor ______ alemán?", "de"],
    ["—", "Sí, es él.", ""]]},
  {"type": "blank", "title": "练习三 · 动词变位填空（用括号动词正确形式）", "dialog": [
    ["Ana:", "Oye, Paco, ¿dónde (estudiar) ?", "estudias"],
    ["Paco:", "(estudiar) en la universidad.", "Estudio"],
    ["Ana:", "¿(tener) clases esta tarde?", "Tienes"],
    ["Paco:", "Sí, (tener) tres clases de chino.", "tengo"],
    ["—", "Wang Jun y Li Dan (ser) estudiantes de español. (estar) en Cuba.", "son|Están"],
    ["—", "(tener) clases de lectura y conversación todos los días.", "Tienen"],
    ["—", "(trabajar) mucho pero (estar) muy contentos.", "Trabajan|están"]]},
  {"type": "fill", "title": "练习四 · 补全单词字母", "items": [["Pa__co__（人名 Paco）","Pa-co"],["__lfonso（人名）","Alfonso"],["estu__dian__tes（学生们）","estudiantes"],["mexica__os（墨西哥人）","mexicanos"],["__onten__os（高兴的）","contentos"],["pre__sen__to（我介绍）","presento"],["__mi__gos（朋友们）","amigos"]]},
  {"type": "oral", "title": "练习五 · 口头完成对话（参考答案）", "qa": [
    ["□ Oye, Manolo, ¿tienen ustedes profesores latinoamericanos?", "■ Sí, tenemos dos profesores latinoamericanos."],
    ["□ ¿Son buenos?", "■ Sí, trabajan mucho."],
    ["□ ¿Quién es ese señor?", "■ Es Fernando Ramírez, nuestro profesor de alemán."]]}]
}

# ============ UNIDAD 3 ============
U3 = {
 "n": 3, "unit": "UNIDAD 3 · 第三课", "title": "家庭与日常 · La casa de Juan",
 "funciones": ["介绍家庭成员", "叙述日常活动"],
 "textos": [
  {"no": "3-1", "title": "La casa de Juan", "actors": ["Juan"], "mono": "La casa de Juan tiene muchas habitaciones y está en Lima, Perú. Toda su familia vive en ella. El padre de Juan es médico. Trabaja en un hospital. Su madre es profesora. Enseña inglés en un colegio. Juan tiene dos hermanos: una chica y un chico. Son menores que él. Van al colegio. Los abuelos, ya muy mayores, no trabajan. Juan estudia bachillerato (la secundaria). Todos los días se levanta muy temprano. Se baña, se cepilla los dientes y se peina. Después de desayunar, primero lleva a sus hermanos al colegio (la escuela) y luego toma un autobús para ir al instituto (a su centro de estudios). Por la mañana tiene cuatro clases y por la tarde, también cuatro. Todo el día está muy ocupado, por eso regresa a casa muy tarde.", "monoZh": "胡安家有很多房间，位于秘鲁利马，全家人都住在里面。胡安的父亲是医生，在医院工作；母亲是老师，在一所小学教英语。胡安有两个弟妹：一女一男，都比他小，在上小学；祖父母年纪已很大，不工作了。胡安在读高中。每天他起得很早，洗澡、刷牙、梳头。早饭后先送弟妹去小学，然后坐公交车去他的中学。上午四节课，下午也是四节，一整天都很忙，所以回家很晚。"},
  {"no": "3-2", "title": "¿Cuántos son en tu familia?", "actors": ["Señora", "José"], "lines": [
    ["Señora", "Hola, chico, eres José, ¿no?", "你好，小伙子，你是何塞，对吧？"],
    ["José", "Sí, señora, buenos días. Soy José.", "是的，女士，早上好。我是何塞。"],
    ["Señora", "¿De dónde eres? Pareces latinoamericano.", "你是哪里人？你看起来像拉美人。"],
    ["José", "Sí, soy peruano y vivo en Lima.", "是的，我是秘鲁人，住在利马。"],
    ["Señora", "¿Es grande la ciudad de Lima?", "利马是个大城市吗？"],
    ["José", "Sí, es una ciudad bastante grande.", "是的，是座相当大的城市。"],
    ["Señora", "Vives allí con tu familia, ¿verdad?", "你和家人住在那儿，对吧？"],
    ["José", "Sí, señora.", "是的，女士。"],
    ["Señora", "¿Cuántos son?", "家里有几口人？"],
    ["José", "Somos siete: mis abuelos, mis padres, mis hermanos y yo.", "我们有七口人：我的祖父母、父母、弟妹们和我。"],
    ["Señora", "Supongo que tu casa es grande.", "我想你家一定很大。"],
    ["José", "Sí, tenemos una casa con una sala de estar, cuatro dormitorios, una cocina y dos cuartos de baño.", "是的，我们有一栋房子，带一间客厅、四间卧室、一个厨房和两个卫生间。"],
    ["Señora", "¿Estudias en la universidad?", "你在上大学吗？"],
    ["José", "¡Qué va! Estoy todavía en el bachillerato. Mis hermanos van a un colegio.", "哪里呀！我还在读高中。我的弟妹们上小学。"],
    ["Señora", "¡Qué día tan recargado! Todo el tiempo estás ocupado.", "真是紧凑的一天！你总是很忙。"]]}],
 "vocab": [["casa","f.","家，房子"],["habitación","f.","房间"],["Lima","","利马"],["Perú","","秘鲁"],["familia","f.","家庭"],["vivir","intr.","住，生活"],["padre","m.","父亲"],["médico, ca","m., f.","医生"],["hospital","m.","医院"],["madre","f.","母亲"],["inglés","m.","英语"],["colegio","m.","小学"],["hermano, na","m., f.","兄弟；姊妹"],["menor","adj.","年纪较小的"],["ir","intr.","去"],["abuelo, la","m., f.","祖父母；外祖父母"],["ya","adv.","已经；好了"],["mayor","adj.","年纪大的"],["bachillerato","m.","高中"],["secundaria","f.","中学"],["levantarse","prnl.","起床"],["temprano","adv.","早"],["bañarse","prnl.","洗澡"],["cepillarse","prnl.","刷洗"],["diente","m.","牙"],["peinarse","prnl.","梳头"],["después de","loc. adv.","在……之后"],["desayunar","intr.","吃早饭"],["primero","adv.","首先"],["llevar","tr.","送去，带去"],["escuela","f.","学校"],["luego","adv.","之后"],["tomar","tr.","拿；乘坐"],["autobús","m.","公共汽车"],["para","prep.","为了"],["instituto","m.","中学"],["por la mañana","loc. adv.","上午"],["cuánto","adj./adv.","多少"],["sala de estar","","客厅"],["dormitorio","m.","卧室"],["cocina","f.","厨房"],["cuarto de baño","","卫生间"],["vivir con","","与……一起住"],["parecer","intr.","好像"],["suponer","tr.","猜想"]],
 "gramatica": [
  {"t": "形容词的性数一致", "body": "形容词须与所修饰名词（或系表结构主语）保持性数一致：El chico es mexicano. / Los chicos son mexicanos. / La chica está ocupada, pero contenta. / Las chicas están ocupadas, pero contentas."},
  {"t": "非重读物主形容词", "body": "置于名词前表所属：mi/mis、tu/tus、su/sus、nuestro(-a/-s/-as)、vuestro(-a/-s/-as)、su/sus。用法要点：① 与名词单复数一致（mis padres）；② nuestro/vuestro 还须与名词性一致（nuestra habitación、nuestras habitaciones）；③ 性数取决于所修饰名词、与所指人无关。例：Mis padres trabajan en la universidad. Vuestro dormitorio está ahí. ¿Es tu novio latinoamericano?"},
  {"t": "不规则动词 IR 现在时", "body": "voy / vas / va / vamos / vais / van。核心义「去、前往」：Los hermanos de José van a la universidad. ¿Adónde van ustedes?"},
  {"t": "介词 A 的用法", "body": "① 表方向/目的（van a la universidad）；② 与 dónde 合写为 adónde（¿Adónde van?）；③ 与定冠词 el 缩合为 al（van al colegio、vamos al hospital）。"},
  {"t": "移行规则", "body": "① 单词须按音节断开移行，行尾音节后加「-」（habita-ciones、tem-prano、cole-gio）；② 音节少的词整个移至下一行，不拆分（por、la、eso 不拆）。"}],
 "fonetica": [
  {"t": "辅音 z / c(e,i) / f / j / g / ñ / h", "body": "z 发 [θ]（西班牙）或 [s]（拉美）：zapato；c 在 e/i 前同 z：cinco、ceja；f 唇齿擦音 [f]：foto；j 与 g(e,i) 发 [x]（小舌擦音）：jefe、gente、girasol；ñ 舌面前贴硬腭鼻音 [ɲ]：mañana（注意 ña 与 nia 的区别：ña 整个舌面接触、nia 只有舌尖）；h 不发音但不可省略：hola、hijo。"},
  {"t": "二重元音 ai / io / iu", "body": "ai（baile、aire）、io（miope、limpio）、iu（ciudad、diurno）。与 ia/ie/ue 一样算一个音节，划分音节时不可拆开。"},
  {"t": "辅音连缀", "body": "词首或元音之间的相邻辅音（tr、br 等）快速过渡，勿在第一个辅音后加「额」音或停顿：trama、tres、brazo、abrir。"},
  {"t": "陈述句与疑问句语调", "body": "陈述句：从头保持高度，句末下降（Esta es la casa de nuestro profesor.）；并列成分逗号处平直微停、y 前上升（Somos siete: mis abuelos, mis padres, mis hermanos y yo.）。特殊疑问句：疑问词置句首重读、升至最高后下降（¿Cuántos son en tu familia?）；一般疑问句：句首高、句中降、句末升（¿Tienen ustedes una casa muy grande?）"}],
 "ejercicios": [
  {"type": "blank", "title": "练习一 · 选词填空（foto de mi familia 对话）", "dialog": [
    ["□", "Esta es la foto de mi ______ .", "familia"],
    ["■", "¿Son estos dos ancianos ______ abuelos?", "tus"],
    ["□", "Sí. El hombre de edad mediana es ______ padre y la mujer de pelo corto es mi madre.", "mi"],
    ["■", "¿Quién ______ la chica?", "es"],
    ["□", "Es mi hermana. El hombre de al lado es ______ marido. Es argentino.", "su"],
    ["■", "Y la mujer rubia, ¿quién ______?", "es"],
    ["□", "Es mi tía Antonia, hermana ______ mi madre.", "de"]]},
  {"type": "blank", "title": "练习二 · 口头问答填空（cuántos sois en tu familia）", "dialog": [
    ["□", "Hola, Liu, ¿qué ______ ?", "tal"],
    ["■", "Bien, ¿y tú?", ""],
    ["□", "Muy bien. Ahora vivo con mi familia.", ""],
    ["■", "Y ¿ ______ sois en tu familia?", "cuántos"],
    ["□", "Somos muchos: ______ abuelos, mis padres, mi tío y su mujer, y mis primos.", "mis"],
    ["■", "¿No ______ hermanos?", "tienes"],
    ["□", "No. Soy hijo único.", ""]]},
  {"type": "plural", "title": "练习三 · 写出复数形式（含 z 结尾与辅音结尾规则）", "items": [["habitación","habitaciones"],["autobús","autobuses"],["lá-piz→（z→c 加 es）","lápices"],["ciudad","ciudades"],["joven","jóvenes"],["examen","exámenes"],["hospital","hospitales"],["colegio","colegios"]]},
  {"type": "oral", "title": "练习四 · 口头完成对话（参考答案）", "qa": [
    ["□ ¿Es grande la ciudad de Lima?", "■ Sí, es una ciudad bastante grande."],
    ["□ ¿Vives allí con tu familia?", "■ Sí, vivimos los siete: mis abuelos, mis padres, mis hermanos y yo."],
    ["□ ¿Qué hace tu padre?", "■ Es médico. Trabaja en un hospital."],
    ["□ ¿Cuántas clases tienes por la mañana?", "■ Tengo cuatro clases por la mañana y también cuatro por la tarde."]]}]
}


# ============ UNIDAD 4 ============
U4 = {
 "n": 4, "unit": "UNIDAD 4 · 第四课", "title": "日常作息 · ¿Por qué no me hablas más de tu vida?",
 "funciones": ["谈论日常活动", "评论"],
 "textos": [
  {"no": "4-1", "title": "¿Por qué no me hablas más de tu vida?", "actors": ["Yolanda", "José"], "lines": [
    ["Yolanda", "Hola, José. ¡Tú también en España! ¡Qué casualidad!", "你好，何塞。你也在西班牙！真巧！"],
    ["José", "¡Qué alegría de volver a verte! ¿Qué haces por aquí?", "真高兴再见到你！你在那边做什么？"],
    ["Yolanda", "Vengo a un curso de verano. España organiza estos cursos todos los años. ¿Y tú? ¿Llevas mucho tiempo aquí?", "我来参加暑期课程。西班牙每年都办这些课程。你呢？你在那儿很久了吗？"],
    ["José", "Sí, llevo año y medio en una universidad del país. Estoy en un curso de doctorado.", "是的，我在这个国家的一所大学待了一年半。我正在读博士课程。"],
    ["Yolanda", "¡Doctorado! ¡Y yo sin saberlo! ¿Por qué no me hablas más de tu vida?", "读博士！我还不知道呢！你怎么不跟我说说你的生活？"],
    ["José", "En realidad no hay mucho que decir. Todos los días hago lo mismo: me levanto a las siete en punto, me baño, me cepillo los dientes, me peino y luego voy al comedor de estudiantes a tomar el desayuno. Como las clases no comienzan hasta las nueve, todavía tengo tiempo para leer. Repaso las lecciones estudiadas y me preparo para las nuevas. A las ocho y media salgo de la residencia y voy a la facultad en metro.", "其实没什么好说的。我每天都一样：七点整起床，洗澡，刷牙，梳头，然后去学生食堂吃早饭。课要到九点才开始，所以我还有时间看书。复习学过的功课，准备新的。八点半离开宿舍，坐地铁去系里。"],
    ["Yolanda", "¡Vaya horario más apretado! ¡Y eso, antes de comenzar la jornada real!", "这作息真紧凑！而且这还是正式一天开始之前！"],
    ["José", "Pues ya ves. Al mediodía, almuerzo en un comedor del campus. Después me quedo en la biblioteca casi toda la tarde para estudiar.", "嗯，是啊。中午我在校园食堂吃午饭。之后我几乎整个下午都泡在图书馆学习。"]]},
  {"no": "4-2", "title": "Tenemos un horario muy apretado", "actors": [], "mono": "Los estudiantes universitarios tenemos un horario muy apretado. Nos levantamos muy temprano. Después de bañarnos, si todavía nos queda tiempo, leemos algo antes del desayuno. Al comenzar las clases, ya apenas tenemos tiempo para respirar. Por eso, después del almuerzo, tenemos que descansar una hora. Por la tarde, muchos de nosotros siempre hacemos algo de deporte. Por la noche, hacemos los trabajos de casa. Nos acostamos a las once. ¿Estamos contentos con nuestra vida estudiantil? Aunque terminamos la jornada muy cansados, yo digo que sí.", "monoZh": "大学生们的作息非常紧凑。我们起得很早。洗完澡如果还有时间，早饭前读点东西。课一开始，我们几乎连喘气的工夫都没有。所以午饭之后必须休息一小时。下午，我们中许多人总要做点运动。晚上，写作业。十一点上床。我们对自己的学生生活满意吗？虽然一天下来累得够呛，但我说是的。"}],
 "vocab": [["por qué","adv.","为什么"],["hablar","intr.","谈论"],["más","adv.","更多地"],["vida","f.","生活"],["España","","西班牙"],["casualidad","f.","偶然性"],["alegría","f.","欢乐，欣喜"],["volver a + inf.","","再一次，重新"],["ver","tr.","看见"],["qué","pron.","什么"],["hacer","tr.","做，干"],["aquí","adv.","这里"],["venir","intr.","来"],["curso","m.","学年；教程"],["verano","m.","夏天"],["organizar","tr.","组织"],["estos, tas","adj.","这些"],["llevar + 时间 + 地点","","在……地方呆……时间"],["medio","adj.","半"],["doctorado","m.","博士学位"],["sin","prep.","没有"],["saber","tr.","知道"],["decir","tr.","说"],["lo mismo","","同样的事情"],["en punto","loc. adv.","整点"],["comedor","m.","饭厅，食堂"],["comenzar","tr./intr.","开始"],["leer","tr./intr.","读，看"],["repasar","tr.","复习"],["lecci￳n","f.","功课"],["estudiado, da","p. p.","学过的"],["prepararse","prnl.","准备"],["nuevo, va","adj.","新"],["salir","intr.","离开"],["residencia","f.","公寓"],["facultad","f.","（院）系"],["metro","m.","地铁"],["horario","m.","作息时间"],["apretado, da","adj.","紧凑的"],["antes de","loc. adv.","在……之前"],["jornada","f.","工作日"],["real","adj.","真正的"],["al mediodía","loc. adv.","中午"],["almorzar","intr.","吃午饭"],["campus","m.","大学校园"],["quedarse","prnl.","呆，留在"],["biblioteca","f.","图书馆"],["casi","adv.","几乎"],["quedar","intr.","剩下，还有"],["algo","pron.","一点，一些"],["apenas","adv.","几乎没有"],["respirar","tr./intr.","呼吸"],["tener que + inf.","","必须"],["descansar","intr.","休息"],["por la tarde","loc. adv.","下午"],["deporte","m.","运动"],["por la noche","loc. adv.","晚上"],["acostarse","prnl.","上床睡觉"],["aunque","conj.","虽然"],["terminar","tr.","结束"],["cansado, da","adj.","累的"]],
 "gramatica": [
  {"t": "不定冠词 un / una", "body": "只有阳性 un、阴性 una 两个单数形式，用在名词前保持性一致，标出「未知/非指定」概念：un profesor、una escuela。注意：表示职业的名词不加不定冠词（西语与英语不同）：Yo soy profesor. Tú eres estudiante."},
  {"t": "指示形容词与指示代词", "body": "三组：este/esta（近指，说话人身边）、ese/esa（近指听话人）、aquel/aquella（远指，双方远处），单复数各四形式；代词另有中性形式 esto/eso/aquello（指抽象事物）。este 指说话人近处、aquel 指远处；指人时西语少用 ese 系列（有轻蔑感），常用定冠词替代。"},
  {"t": "代词式动词（自复代词 me/te/se/nos/os/se）", "body": "主语既是施事又是受事时用代词式动词：自复代词置于变位动词之前分写（Yo me levanto. Ella se peina.）。与情态动词连用时原形+代词可前可分写或后合写（Me quiero acostar / Quiero acostarme）。"},
  {"t": "七个不规则动词现在时变位", "body": "ACOSTARSE（o→ue）：me acuesto…；COMENZAR（z→c、o→ue）：comienzo…；DECIR（e→i）：digo…；HACER（yo 特殊）：hago…；SALIR（yo 特殊）：salgo…；VENIR（e→ie）：vengo…；VOLVER（o→ue）：vuelvo…。变位表见下方。"},
  {"t": "感叹句 (I)", "body": "前后必须用倒感叹号 ¡ 和正感叹号 ！。结构：¡Qué + 形容词/副词（¡Qué día tan bonito! 多好的天气啊！）、¡Cuánto(s) + 名词（¡Cuánta gente hay! 街上人真多啊！）；独立感叹词：¡ay! 哎呀、¡oh! 哦、¡caramba! 好家伙、¡olé! 好哇。"}],
 "fonetica": [
  {"t": "辅音 g / rr / y", "body": "g 在 a/o/u 前发 [g]（gato），在 e/i 前发 [x]（gente、jefe）；rr 舌尖颤动多次（perro、rojo）；y 发 [ʝ]（yo、ya）。注意 güe/güi 中 ü 保留（guerra、pingüino）。"},
  {"t": "二重元音 ua / uo / ei / oi / ui", "body": "ua（cuatro、cualquiera）、uo（cuota）、ei（rey、ley）、oi（oigo、hoy）、ui（muy、buitre）。二重元音算一个音节，划分时不可拆开。"},
  {"t": "二重元音中的重音与音节", "body": "弱+强二重元音重读落在强元音（estudiante、tiempo）；弱+弱重读一般落在第二个弱元音（ruido、diurno）；两个强元音相邻或弱元音带重音符号时不构成二重元音，分属两个音节（días=dí-as、país=pa-ís）。"}
 ],
 "ejercicios": [
  {"type": "syllable", "title": "练习一 · 标注重读音节并划分音节", "items": [["estudiante","es-tu-dian-te"],["casualidad","ca-sua-li-dad"],["alegría","a-le-gría"],["limpiarse","lim-piar-se"],["estudiantil","es-tu-dian-til"],["diente","dien-te"],["lección","lec-ción"],["todavía","to-da-vía"],["apretado","a-pre-ta-do"],["biblioteca","bi-blio-te-ca"]]},
  {"type": "blank", "title": "练习二 · 冠词填空（定冠词/不定冠词）", "dialog": [
    ["—", "Tengo ______ amigo cubano. Estudia chino en ______ instituto de Beijing.", "un|un"],
    ["—", "Tiene cuatro clases por ______ mañana y dos por ______ tarde.", "la|la"],
    ["—", "Susana es médica. Está muy ocupada todos ______ días.", "los"],
    ["—", "Se levanta antes de ______ seis y se acuesta a ______ once.", "las|las"],
    ["—", "Este es ______ horario muy apretado.", "un"]]},
  {"type": "oral", "title": "练习三 · 口头问答（参考答案）", "qa": [
    ["□ ¿Cuántos sois en tu familia?", "■ Somos cinco."],
    ["□ ¿Adónde va el hermano de Fernando?", "■ Va al colegio."],
    ["□ ¿Cuántos años tiene Enrique?", "■ Tiene veinte años cumplidos."],
    ["□ ¿Qué vamos a pedir?", "■ Vamos a pedir una ensalada de verduras."],
    ["□ ¿De dónde vienen Carmen y Susana?", "■ Vienen de México."]]}
 ]
}

COURSES = [U1, U2, U3, U4]
import json as _json, os as _os
_u5 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u5.json"), encoding="utf-8"))
COURSES.append(_u5)
_u6 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u6.json"), encoding="utf-8"))
COURSES.append(_u6)
_u7 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u7.json"), encoding="utf-8"))
COURSES.append(_u7)
_u8 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u8.json"), encoding="utf-8"))
COURSES.append(_u8)
_u9 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u9.json"), encoding="utf-8"))
COURSES.append(_u9)
_u10 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u10.json"), encoding="utf-8"))
COURSES.append(_u10)
_u11 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u11.json"), encoding="utf-8"))
COURSES.append(_u11)
_u12 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u12.json"), encoding="utf-8"))
COURSES.append(_u12)
_u13 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u13.json"), encoding="utf-8"))
COURSES.append(_u13)
_u14 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u14.json"), encoding="utf-8"))
COURSES.append(_u14)
_u15 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u15.json"), encoding="utf-8"))
COURSES.append(_u15)
_u16 = _json.load(open(_os.path.join(_os.path.dirname(__file__), "units", "u16.json"), encoding="utf-8"))
COURSES.append(_u16)

# ============ 纸本教材风模板 ============
PAGE_CSS = """
:root{--paper:#F5F0E4;--card:#FFFEF8;--ink:#2D2A24;--ink2:#57503F;--sub:#8B8271;--accent:#A63A2B;--accent2:#C05843;--wash:#F0E6D2;--border:#E2D8C2;--gold:#8B5E3C;--ok:#3E7C4F;--no:#B3402F;--warn:#B07C2A;--serif:"Songti SC","STSong","SimSun",serif}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;background:var(--paper);color:var(--ink);min-height:100vh}
body::before{content:'';position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse 90% 60% at 50% -5%,rgba(166,58,43,.05),transparent 70%)}
.wrap{position:relative;z-index:1;max-width:940px;margin:0 auto;padding:26px 22px 70px}
.masthead{display:flex;align-items:center;gap:14px;flex-wrap:wrap;border-bottom:4px double var(--gold);padding-bottom:14px;margin-bottom:18px}
.back{color:var(--ink2);text-decoration:none;font-size:13px;padding:6px 12px;border:1px solid var(--border);border-radius:8px;background:var(--card)}
.bookmark{font-family:var(--serif);font-size:13px;color:#fff;background:var(--accent);padding:6px 14px;border-radius:4px 4px 0 0;font-weight:700;letter-spacing:2px}
h1{font-family:var(--serif);font-size:25px;font-weight:900;letter-spacing:1px;color:var(--ink)}
h1 em{font-style:normal;color:var(--accent)}
.subline{font-size:13.5px;color:var(--ink2);margin-top:8px;line-height:1.8}
.subline b{color:var(--gold)}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:20px 0}
.tab{padding:9px 16px;border:1px solid var(--border);background:var(--card);color:var(--ink2);font-size:14px;cursor:pointer;border-radius:0 0 10px 10px;border-top:3px solid var(--gold);opacity:.85;font-family:var(--serif);font-weight:700}
.tab.on{color:var(--accent);border-top-color:var(--accent);background:#fff}
.panel{display:none;animation:fadeIn .3s}
.panel.on{display:block}
.card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:20px 22px;margin-bottom:16px;box-shadow:0 2px 6px rgba(90,70,40,.06)}
.card h3{font-family:var(--serif);font-size:17px;color:var(--ink);margin-bottom:10px;padding-left:12px;border-left:4px solid var(--accent)}
.hint{font-size:13px;color:var(--sub);line-height:1.8}
.tline{padding:11px 14px;border:1px solid var(--border);border-left:3px solid var(--gold);border-radius:0 10px 10px 0;margin-bottom:7px;cursor:pointer;background:#fff;transition:all .15s}
.tline:hover{border-color:var(--gold);background:var(--wash)}
.tline .spk{font-family:var(--serif);font-size:12px;color:var(--accent);font-weight:800;margin-right:10px;min-width:64px;display:inline-block}
.tline .es{font-size:15.5px;line-height:1.75}
.tline .zh{display:none;font-size:13.5px;color:var(--ink2);margin-top:6px;padding-top:6px;border-top:1px dashed var(--border)}
.tline.open .zh{display:block}
.mono{padding:14px 16px;border:1px solid var(--border);border-left:4px solid var(--gold);border-radius:0 10px 10px 0;background:#fff;font-size:15.5px;line-height:2;cursor:pointer}
.mono .zh{display:none;font-size:13.5px;color:var(--ink2);margin-top:8px;padding-top:8px;border-top:1px dashed var(--border);line-height:1.9}
.mono.open .zh{display:block}
.showall{font-size:13px;color:var(--accent);cursor:pointer;padding:5px 14px;border:1px solid var(--accent);border-radius:999px;display:inline-block;margin-top:8px;background:#fff}
.vrow{display:flex;align-items:baseline;gap:12px;padding:10px 14px;border-bottom:1px solid var(--border);cursor:pointer;transition:background .15s;background:#fff}
.vrow:hover{background:var(--wash)}
.vrow.m1 .es{color:var(--ok)} .vrow.m2 .es{color:var(--warn)} .vrow.m3 .es{color:var(--no)}
.vrow .es{font-size:15.5px;font-weight:700;min-width:150px}
.vrow .pos{font-size:12px;color:var(--sub);min-width:80px;font-style:italic}
.vrow .zh{font-size:14px;color:var(--ink2);flex:1}
.vrow .mark{font-size:14px}
.stat{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0;font-size:12.5px}
.stat span{padding:5px 12px;border:1px solid var(--border);border-radius:999px;background:#fff;color:var(--ink2)}
.gcard{border:1px solid var(--border);border-radius:12px;background:var(--card);padding:18px 20px;cursor:pointer;margin-bottom:12px}
.gcard:hover{border-color:var(--gold)}
.gcard .gt{font-family:var(--serif);font-size:16.5px;font-weight:900;color:var(--accent);margin-bottom:6px}
.gcard .gs{font-size:12px;color:var(--sub)}
.gcard .gp{font-size:14.5px;color:var(--ink2);line-height:2;display:none}
.gcard.open .gp{display:block}
.gcard.open .gs{display:none}
.tbl{width:100%;border-collapse:collapse;font-size:14px;margin:10px 0;background:#fff}
.tbl th,.tbl td{padding:10px 14px;border:1px solid var(--border);text-align:left}
.tbl th{font-family:var(--serif);background:var(--wash);color:var(--ink2);font-size:13px}
.tbl td{color:var(--ink2);font-size:14.5px}
.tbl td.vf{color:var(--accent);font-weight:800;font-family:var(--serif)}
.exitem{padding:14px 16px;border:1px solid var(--border);border-radius:10px;margin-bottom:10px;background:#fff}
.exitem .stem{font-size:15px;line-height:1.9}
.exitem .stem b{color:var(--accent)}
input.q{width:100%;padding:10px 14px;border:1px solid var(--border);border-radius:8px;background:var(--paper);color:var(--ink);font-size:15px;outline:none;margin:4px 0;font-family:inherit}
input.q:focus{border-color:var(--accent);background:#fff}
.dline{padding:9px 12px;border-left:3px solid var(--gold);margin-bottom:6px;font-size:14.5px;line-height:2;color:var(--ink2);background:#fff;border-radius:0 8px 8px 0}
.dline b{color:var(--accent)}
.exp{margin-top:8px;padding:10px 14px;border-radius:8px;background:var(--wash);border-left:3px solid var(--gold);font-size:13.5px;color:var(--ink2);line-height:1.9}
.exp b{color:var(--accent)}
.btn{display:inline-block;padding:9px 20px;border-radius:8px;border:1.5px solid var(--accent);background:var(--accent);color:#fff;font-size:14px;font-weight:700;cursor:pointer}
.btn.ghost{background:#fff;color:var(--accent)}
.note{font-size:12px;color:var(--sub);margin-top:18px;text-align:center;line-height:1.9;border-top:1px solid var(--border);padding-top:14px}
.empty{text-align:center;color:var(--sub);font-size:14px;padding:20px 0}
@keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
@media print{.tabs,.back{display:none!important}}
"""

PAGE_JS = r"""
(function(){
var D = window.XD;
document.getElementById("funciones").innerHTML = "交际功能：" + D.funciones.map(function(f){ return "<b>" + f + "</b>"; }).join(" · ");

document.querySelectorAll(".tab").forEach(function(t){
  t.onclick = function(){
    document.querySelectorAll(".tab").forEach(function(x){ x.classList.remove("on"); });
    t.classList.add("on");
    document.querySelectorAll(".panel").forEach(function(p){ p.classList.remove("on"); });
    document.getElementById("p-" + t.dataset.p).classList.add("on");
  };
});

/* 课文精读 */
var pT = document.getElementById("p-texto");
var h = "";
D.textos.forEach(function(tx, i){
  h += '<div class="card"><h3>' + tx.no + ' · ' + tx.title + '</h3>';
  if(tx.actors && tx.actors.length) h += '<div class="hint" style="margin-bottom:10px">出场：' + tx.actors.join(' / ') + ' · 点击句子显示中文</div>';
  if(tx.intro) h += '<div class="tline"><span class="es">' + tx.intro + '</span><span class="zh">' + tx.introZh + '</span></div>';
  if(tx.mono){ h += '<div class="mono"><span class="es">' + tx.mono + '</span><span class="zh">' + tx.monoZh + '</span></div>'; }
  (tx.lines || []).forEach(function(l){
    h += '<div class="tline"><span class="spk">' + l[0] + '</span><span class="es">' + l[1] + '</span><span class="zh">' + l[2] + '</span></div>';
  });
  h += '<span class="showall" data-a="' + i + '">⇕ 显示全部中文</span></div>';
});
pT.innerHTML = h;
pT.querySelectorAll(".tline, .mono").forEach(function(el){ el.onclick = function(){ el.classList.toggle("open"); }; });
pT.querySelectorAll(".showall").forEach(function(b){
  b.onclick = function(){
    var box = b.parentNode.querySelectorAll(".tline, .mono");
    var anyClosed = Array.prototype.some.call(box, function(x){ return !x.classList.contains("open"); });
    box.forEach(function(x){ x.classList.toggle("open", anyClosed); });
    b.textContent = anyClosed ? "⇕ 隐藏全部中文" : "⇕ 显示全部中文";
  };
});

/* 词汇表 */
var VKEY = "xd_u" + D.n + "_vocab";
function vload(){ try{ return JSON.parse(localStorage.getItem(VKEY)) || {} }catch(e){ return {} } }
var VM = vload();
var pV = document.getElementById("p-vocab");
function renderVocab(){
  var c = [0, 0, 0, 0];
  D.vocab.forEach(function(w){ c[VM[w[0]] || 0]++; });
  var h2 = '<div class="card"><h3>VOCABULARIO · 本课词汇（' + D.vocab.length + ' 条）</h3>'
    + '<div class="hint">点击词条循环标记：未标 → ✅ 认识 → 🟡 模糊 → ❌ 不认识（与遗忘曲线复习联动的前提，先本地）</div>'
    + '<div class="stat"><span style="color:var(--ok)">✅ ' + c[1] + '</span><span style="color:var(--warn)">🟡 ' + c[2] + '</span><span style="color:var(--no)">❌ ' + c[3] + '</span><span>未标 ' + c[0] + '</span>'
    + '<span style="flex:100%"></span><span class="showall" id="vreset">重置标记</span></div></div>'
    + '<div class="card" style="padding:6px 0">';
  D.vocab.forEach(function(w){
    var lv = VM[w[0]] || 0;
    h2 += '<div class="vrow m' + lv + '" data-w="' + w[0] + '"><span class="es">' + w[0] + '</span><span class="pos">' + (w[1] || "—") + '</span><span class="zh">' + w[2] + '</span><span class="mark">' + ["", "✅", "🟡", "❌"][lv] + '</span></div>';
  });
  h2 += '</div>';
  pV.innerHTML = h2;
  pV.querySelectorAll(".vrow").forEach(function(r){
    r.onclick = function(){
      var w = r.dataset.w;
      VM[w] = ((VM[w] || 0) + 1) % 4;
      if(VM[w] === 0) delete VM[w];
      localStorage.setItem(VKEY, JSON.stringify(VM));
      renderVocab();
    };
  });
  document.getElementById("vreset").onclick = function(){
    if(confirm("重置本课全部标记？")){ VM = {}; localStorage.setItem(VKEY, "{}"); renderVocab(); }
  };
}
renderVocab();

/* 语法 + 语音 */
function renderCards(panelId, list){
  var p = document.getElementById(panelId);
  p.innerHTML = list.map(function(g){
    return '<div class="gcard"><div class="gt">' + g.t + '</div><div class="gs">🃏 点击展开</div><div class="gp">' + g.body + '</div></div>';
  }).join("");
  p.querySelectorAll(".gcard").forEach(function(c){ c.onclick = function(){ c.classList.toggle("open"); }; });
}
renderCards("p-gram", D.gramatica);
renderCards("p-fone", D.fonetica);

/* 变位表（语法区追加） */
if(D.conj){
  var pg = document.getElementById("p-gram");
  D.conj.forEach(function(c){
    var hT = '<div class="card"><h3>' + c.title + '</h3><table class="tbl"><tr><th>人称</th><th>变位</th>' + (c.ex ? "<th>例句</th>" : "") + "</tr>";
    c.rows.forEach(function(r){
      hT += "<tr><td>" + r[0] + '</td><td class="vf">' + r[1] + "</td>" + (c.ex ? "<td>" + (r[2] || "") + "</td>" : "") + "</tr>";
    });
    pg.insertAdjacentHTML("beforeend", hT + "</table>" + (c.note ? '<div class="hint" style="margin-top:6px">' + c.note + "</div>" : "") + "</div>");
  });
}

/* 课后练习 */
var pE = document.getElementById("p-ej");
function norm(t){ return String(t).toLowerCase().replace(/[\s\-\u2013]/g, "").replace(/á/g, "a").replace(/é/g, "e").replace(/í/g, "i").replace(/ó/g, "o").replace(/ú/g, "u"); }
var hE = "";
D.ejercicios.forEach(function(ex, i){
  hE += '<div class="card"><h3>' + ex.title + "</h3>";
  if(ex.type === "plural" || ex.type === "syllable" || ex.type === "fill" || ex.type === "hourfill"){
    var label = ex.type === "plural" ? "复数形式" : (ex.type === "syllable" ? "音节划分（用 - 分隔）" : (ex.type === "hourfill" ? "西语钟点表达" : "完整拼写"));
    ex.items.forEach(function(it, j){
      hE += '<div class="exitem"><div class="stem">→ <b>' + it[0] + "</b></div>"
        + '<input class="q" id="ei-' + i + "-" + j + '" placeholder="输入' + label + '，回车判定">'
        + '<div class="exp" id="ef-' + i + "-" + j + '" style="display:none"></div></div>';
    });
  } else if(ex.type === "blank"){
    ex.dialog.forEach(function(l){
      if(!l[1]){ hE += '<div class="dline"><b>' + l[0] + "</b> " + (l[1] || "") + "</div>"; return; }
      var parts = l[1].split("______");
      var anss = l[2].split("|");
      hE += '<div class="dline"><b>' + l[0] + "</b> ";
      parts.forEach(function(p, k){
        hE += p;
        if(k < parts.length - 1){
          hE += '<input class="q qb" data-ans="' + anss[Math.min(k, anss.length - 1)] + '" style="display:inline-block;width:130px;padding:5px 10px;margin:0 4px" placeholder="？">';
        }
      });
      hE += "</div>";
    });
  } else if(ex.type === "oral"){
    ex.qa.forEach(function(q){ hE += '<div class="dline">' + q[0] + '<br>➜ <b>' + q[1] + "</b></div>"; });
    hE += '<div class="hint" style="margin-top:8px">先自己口头完成再对照参考答案；听写配合教材 MP3。</div>';
  }
  hE += "</div>";
});
pE.innerHTML = hE;
D.ejercicios.forEach(function(ex, i){
  if(ex.type === "plural" || ex.type === "syllable" || ex.type === "fill" || ex.type === "hourfill"){
    ex.items.forEach(function(it, j){
      var inp = document.getElementById("ei-" + i + "-" + j);
      var fb = document.getElementById("ef-" + i + "-" + j);
      function judge(){
        var ok = inp.value.trim() !== "" && norm(inp.value) === norm(it[1]);
        fb.style.display = "block";
        fb.innerHTML = ok ? "<b>✅ 正确</b>" : "<b>❌</b> 正确答案：<b>" + it[1] + "</b>";
        inp.style.borderColor = ok ? "var(--ok)" : "var(--no)";
      }
      inp.addEventListener("keyup", function(e){ if(e.key === "Enter") judge(); });
      inp.addEventListener("blur", function(){ if(inp.value.trim()) judge(); });
    });
  }
});
pE.querySelectorAll(".qb").forEach(function(q){
  q.addEventListener("keyup", function(e){
    if(e.key !== "Enter") return;
    var ok = q.value.trim() !== "" && norm(q.value) === norm(q.dataset.ans);
    q.style.borderColor = ok ? "var(--ok)" : "var(--no)";
    if(!ok) q.placeholder = q.dataset.ans;
  });
});
})();
"""


def normalize_bad_chars(obj):
    """修复数据链路中损坏的西语字符（é/í/ú/¡/¿ 等被替换为全角区乱码）"""
    import json as _json
    T = {
        "\uffe1": "\u00e9",  # ￡ -> ￩
        "\uff01": "\u00a1",  # ￁ -> ¡
        "\uff1f": "\u00a1",  # ￟ -> ﾡ
        "\uff95": "\u00bf",  # ﾕ -> ¿
        "\uffe9": "\u00e9",  # ￩ -> ￩
        "\uff7a": "\u00fa",  # ￺ -> ￺
        "\ufffa": "\u00fa",  # ￺ -> ￺
        "\uff69": "\u00e9",  # ￩旧 -> ￩
        "\ufffd": "",
    }
    raw = _json.dumps(obj, ensure_ascii=False)
    for bad, good in T.items():
        raw = raw.replace(bad, good)
    return _json.loads(raw)

def build_course(u):
    conj = []
    if u["n"] == 1:
        conj = [{"title": "SER 陈述式现在时变位表", "rows": [["yo", "soy", "Yo soy Paco."], ["tú", "eres", "¿Eres estudiante?"], ["él / ella / usted", "es", "¿Es usted profesor?"], ["nosotros(as)", "somos", "Somos sus alumnos."], ["vosotros(as)", "sois", "¿Sois estudiantes de chino?"], ["ellos(ellas) / ustedes", "son", "Son mis amigos."]], "note": "现西教学原则：此表必须练到「在对话中脱口而出」。"}]
    elif u["n"] == 2:
        conj = [
        {"title": "规则动词 -ar（hablar）现在时变位", "rows": [["yo", "hablo", "hablo español"], ["tú", "hablas", "¿Hablas chino?"], ["él/ella/usted", "habla", "Ella habla español."], ["nosotros(as)", "hablamos", "Hablamos mucho."], ["vosotros(as)", "habláis", "¿Habláis alemán?"], ["ellos/ustedes", "hablan", "Hablan chino."]], "note": "cantar / estudiar / enseñar / trabajar 同理替换词尾。"},
        {"title": "ESTAR 现在时变位（完全不规则）", "rows": [["yo", "estoy", "Estoy en la clase."], ["tú", "estás", "¿Dónde estás?"], ["él/ella/usted", "está", "¿Cómo estás?"], ["nosotros(as)", "estamos", "Estamos en China."], ["vosotros(as)", "estáis", "Estáis ocupados."], ["ellos/ustedes", "están", "¿De dónde son ustedes?→están"]], "note": "所有人称带重音符号。"},
        {"title": "TENER 现在时变位（e→ie 交替）", "rows": [["yo", "tengo", "Tengo un libro."], ["tú", "tienes", "¿Tienes pluma?"], ["él/ella/usted", "tiene", "Tiene tres clases."], ["nosotros(as)", "tenemos", "Tenemos muchas clases."], ["vosotros(as)", "tenéis", "¿Tenéis clase hoy?"], ["ellos/ustedes", "tienen", "Tienen buena casa."]], "note": "tú/él/ellos 词根 e→ie；yo 有特殊 g。"}]
    elif u["n"] == 4:
        conj = [{"title": "ACOSTARSE（上床睡觉，o→ue）", "rows": [["yo", "me acuesto", "Me acuesto a las once."], ["t￺", "te acuestas", "ﾕA qué hora te acuestas?"], ["￩l/ella/usted", "se acuesta", "El bebé se acuesta temprano."], ["nosotros(as)", "nos acostamos", "Nos acostamos después."], ["vosotros(as)", "os acostéis", "ﾕOs acostéis tarde?"], ["ellos/ustedes", "se acuestan", "Se acuestan al atardecer."]]}, {"title": "COMENZAR（开始，z→c、o→ue）", "rows": [["yo", "comienzo", "Comienzo a estudiar espaéa."], ["t￺", "comienzas", "Comienzas a trabajar."], ["￩l/ella/usted", "comienza", "La pelécula comienza."], ["nosotros(as)", "comenzamos", "Comenzamos la excursién."], ["vosotros(as)", "comenzéis", "Comenzéis el curso."], ["ellos/ustedes", "comienzan", "Las clases comienzan."]]}, {"title": "DECIR（说，e→i）", "rows": [["yo", "digo", "Te digo la verdad."], ["t￺", "dices", "ﾕQué dices?"], ["￩l/ella/usted", "dice", "Mi madre dice que llegaremos tarde."], ["nosotros(as)", "decimos", "Decimos lo que pensamos."], ["vosotros(as)", "decís", "ﾕDecís que querés ir al cine?"], ["ellos/ustedes", "dicen", "Dicen que va a nevar."]]}, {"title": "HACER（做，yo 特殊）", "rows": [["yo", "hago", "Hago la cena."], ["t￺", "haces", "Haces los deberes."], ["￩l/ella/usted", "hace", "Hace mucho calor."], ["nosotros(as)", "hacemos", "Hacemos un viaje."], ["vosotros(as)", "hacés", "ﾕHacés la compra?"], ["ellos/ustedes", "hacen", "Hacen mucho ruido."]]}, {"title": "SALIR（出去，yo 特殊）", "rows": [["yo", "salgo", "Salgo de la oficina."], ["t￺", "sales", "Sales con tus amigos."], ["￩l/ella/usted", "sale", "Sal conmigo."], ["nosotros(as)", "salimos", "Salimos a caminar."], ["vosotros(as)", "salís", "ﾕSalís de fiesta?"], ["ellos/ustedes", "salen", "Los museos salen gratis."]]}, {"title": "VENIR（来，e→ie）", "rows": [["yo", "vengo", "Vengo a tu casa."], ["t￺", "vienes", "Vienes muy temprano."], ["￩l/ella/usted", "viene", "El profesor viene."], ["nosotros(as)", "venimos", "Venimos del supermercado."], ["vosotros(as)", "venís", "ﾕVenís a la fiesta?"], ["ellos/ustedes", "vienen", "Muchos turistas vienen."]]}, {"title": "VOLVER（返回，o→ue）", "rows": [["yo", "vuelvo", "Vuelvo a casa."], ["t￺", "vuelves", "Vuelves del viaje."], ["￩l/ella/usted", "vuelve", "Mi padre vuelve de Madrid."], ["nosotros(as)", "volvemos", "Volvemos al restaurante."], ["vosotros(as)", "volvéis", "ﾕVolvéis a vuestra ciudad?"], ["ellos/ustedes", "vuelven", "Los pajaros vuelven al norte."]]}]
    else:
        conj = [{"title": "IR 现在时变位（完全不规则）", "rows": [["yo", "voy", "Voy al instituto."], ["tú", "vas", "¿Adónde vas?"], ["él/ella/usted", "va", "Él va al colegio."], ["nosotros(as)", "vamos", "Vamos al hospital."], ["vosotros(as)", "vais", "¿Vais a la universidad?"], ["ellos/ustedes", "van", "Van a la escuela."]], "note": "a + el 缩合为 al。"},
        {"title": "非重读物主形容词速查", "rows": [["我的", "mi / mis", "mis padres"], ["你的", "tu / tus", "tu novio"], ["他/她/您的", "su / sus", "sus amigos"], ["我们的", "nuestro/a/s/as", "nuestra habitación"], ["你们的", "vuestro/a/s/as", "vuestro dormitorio"], ["他们的/诸位的", "su / sus", "sus hermanos"]], "note": "nuestro/vuestro 随名词变性数，其余只变数。"}]

    data = dict(u)
    data["conj"] = conj
    data = normalize_bad_chars(data)
    html = PAGE_TMPL.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    html = html.replace("__BUILD__", BUILD)
    html = html.replace("__LOCAL__", "第一册 · 1-16 / 16 课")
    html = html.replace("__U__", u["unit"]).replace("__T__", u["title"])
    fp = f"{R}/xiandai-{u['n']}.html"
    open(fp, "w", encoding="utf-8").write(html)
    print("生成", fp, len(html), "字符")

PAGE_TMPL = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>现西第一册 · __U__</title>
<style>__CSS__</style>
</head>
<body data-build="__BUILD__">
<div class="wrap">
  <div class="masthead">
    <a class="back" href="xiandai.html">← 课程目录</a>
    <span class="bookmark">现西第一册</span>
    <h1>__U__ <em>__T__</em></h1>
    <span class="showall" style="margin-left:auto">__LOCAL__</span>
  </div>
  <p class="subline" id="funciones"></p>

  <div class="tabs">
    <button class="tab on" data-p="texto">📖 课文精读</button>
    <button class="tab" data-p="vocab">🃏 词汇表</button>
    <button class="tab" data-p="gram">📐 语法精讲</button>
    <button class="tab" data-p="fone">🔊 语音语调</button>
    <button class="tab" data-p="ej">✏️ 课后练习</button>
  </div>

  <div class="panel on" id="p-texto"></div>
  <div class="panel" id="p-vocab"></div>
  <div class="panel" id="p-gram"></div>
  <div class="panel" id="p-fone"></div>
  <div class="panel" id="p-ej"></div>

  <p class="note">📘 素材来源：《现代西班牙语 学生用书1》（董燕生/刘建，外研社）本地教材 + 官方课后答案 · 教学法：变位脱口而出 / 课后练习反复操练<br>数据存本机浏览器（键 xd_u__U__） · build __BUILD__</p>
</div>
<script>
window.XD = __DATA__;
</script>
<script>
__JS__
</script>
<script>
(function(){
  var VER = "__BUILD__";
  var el = document.createElement('div');
  el.style.cssText = 'position:fixed;left:12px;bottom:12px;z-index:2147482000;display:none;font-size:12.5px;font-family:-apple-system,"PingFang SC",sans-serif;background:rgba(166,58,43,.12);color:#A63A2B;border:1px solid rgba(166,58,43,.5);border-radius:10px;padding:9px 16px;cursor:pointer';
  el.textContent = '\U0001F501 检测到新版本 · 点击刷新';
  el.onclick = function(){ location.reload(); };
  document.body.appendChild(el);
  fetch(location.pathname, { cache: 'no-store' }).then(function(r){ return r.text(); }).then(function(t){
    var m = t.match(/data-build="([^"]+)"/);
    if(m && m[1] !== VER) el.style.display = 'block';
  }).catch(function(){});
})();
</script>
<script src="site-auth.js?v=4"></script>
</body>
</html>
"""

PAGE_TMPL = PAGE_TMPL.replace("__CSS__", PAGE_CSS).replace("__JS__", PAGE_JS)

for u in COURSES:
    build_course(u)

# ============ 索引页 ============
idx = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>现代西班牙语 · 辅助学习</title>
<style>""" + PAGE_CSS + """
.course{display:block;text-decoration:none;color:inherit;background:var(--card);border:1px solid var(--border);border-left:5px solid var(--accent);border-radius:12px;padding:20px 24px;margin-bottom:16px;transition:all .2s}
.course:hover{transform:translateY(-3px);box-shadow:0 6px 18px rgba(90,70,40,.14)}
.course .no{font-family:var(--serif);font-size:12px;color:var(--accent);font-weight:800;letter-spacing:2px}
.course h2{font-family:var(--serif);font-size:20px;margin:4px 0 6px;color:var(--ink)}
.course .f{font-size:13.5px;color:var(--ink2)}
.course .meta{font-size:12px;color:var(--sub);margin-top:8px}
</style>
</head>
<body data-build="__BUILD__">
<div class="wrap">
  <div class="masthead">
    <a class="back" href="./">← 返回</a>
    <span class="bookmark">现代西班牙语</span>
    <h1>辅助学习课程 <em>第一册</em></h1>
  </div>
  <p class="subline">按现西教材五板块（交际 → 课文 → 词汇 → 语法语音 → 练习）交互化 · 已完成 <b>16 / 16 课</b>，逐课扩展中 · 学习标记自动云同步</p>
__CARDS__
  <a class="course" href="xiandai-practice.html" style="border-left-color:var(--warn)">
    <span class="no">练习中心</span>
    <h2>大练习 / 小练习</h2>
    <div class="f">覆盖 UNIDAD 1-6 全部变位与语法 · 大练习 20 题综合 + 小练习 10 题速练</div>
    <div class="meta">即时判分 · 答案解析</div>
  </a>
  <a class="course" href="xiandai-knowledge.html" style="border-left-color:var(--danger)">
    <span class="no">知识点速查</span>
    <h2>命令式与核心语法</h2>
    <div class="f">对标多邻国第四章 use commands · 命令式/否定命令/常用句型/语法速查</div>
    <div class="meta">与课程 UNIDAD 1-6 联动</div>
  </a>
  <p class="note">配套资源：《学生用书1》PDF · 官方课后答案 · 课文 MP3 · 视频课 164 课时（A1 阶段对应第一册）</p>
</div>
<script src="site-auth.js?v=4"></script>
</body>
</html>
"""

cards = ""
for u in COURSES:
    cards += f'  <a class="course" href="xiandai-{u["n"]}.html">\n    <span class="no">{u["unit"]}</span>\n    <h2>{u["title"]}</h2>\n    <div class="f">交际功能：{" · ".join(u["funciones"])}</div>\n    <div class="meta">课文 2 篇 · 词汇 {len(u["vocab"])} 条 · 语法 {len(u["gramatica"])} 点 · 练习 {len(u["ejercicios"])} 组</div>\n  </a>\n'
idx = idx.replace("__CARDS__", cards)
open(f"{R}/xiandai.html", "w", encoding="utf-8").write(idx)
print("生成", f"{R}/xiandai.html", len(idx), "字符")
print("全部完成")
