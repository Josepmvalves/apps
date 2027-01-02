"""Builds the public privacy and help pages. Published with GitHub Pages from this folder.
python -X utf8 build.py   (stops if a placeholder, a language or the contact details are missing)"""
import html, os, re, sys
WHO, EMAIL, UPDATED = "Jose Pedro Alves", "jose.pedro.developer@gmail.com", {"maps": "2 January 2027"}
MAPS = "Mapamigo"
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# language: (label, direction, page title, no-data line, [(heading, text)...], help heading, help text)
P = {"maps": (MAPS, [
("en", "English", "Privacy and help", "{app} does not collect any data about you or your child. There is no account, advertising or tracking, and we run no server.", [
 ("What stays on the device", "Which pieces are in place, the language you chose, and whether sound and music are on. We cannot see it."),
 ("Voice", "Names and facts are read aloud by computer-made recordings inside the app, or by the device’s own voice. Nothing is sent over the internet, and the app does not use the microphone."),
 ("Purchases", "Apple handles the payment. We do not receive your name or payment details."),
 ("Crash reports", "If you chose in your device’s settings to share reports with app developers, Apple may send us technical reports. They do not contain your name."),
 ("Links and buying", "Both are behind a question for grown-ups."),
 ("For parents", "Screen Time, in the device’s settings, limits how long the app can be used and can block purchases. Ask to Buy, in Family Sharing, lets you approve each purchase."),
 ("Deleting", "Deleting the app deletes everything it saved.")], "Help", "To ask a question, report a problem or report anything unsuitable for children, write to {email}."),
("pt-BR", "Português", "Privacidade e ajuda", "O {app} não coleta nenhum dado sobre você nem sobre seu filho ou sua filha. Não há conta, anúncios nem rastreamento, e não temos servidor.", [
 ("O que fica no aparelho", "Quais peças estão no lugar, o idioma escolhido e se o som e a música estão ligados. Não temos acesso a isso."),
 ("Voz", "Os nomes e as curiosidades são lidos por gravações feitas por computador, guardadas no app, ou pela voz do próprio aparelho. Nada é enviado pela internet, e o app não usa o microfone."),
 ("Compras", "A Apple cuida do pagamento. Não recebemos seu nome nem seus dados de pagamento."),
 ("Relatórios de falhas", "Se você escolheu, nos ajustes do aparelho, compartilhar relatórios com desenvolvedores, a Apple pode nos enviar relatórios técnicos. Eles não contêm seu nome."),
 ("Links e compras", "Ambos ficam atrás de uma pergunta para adultos."),
 ("Para pais e responsáveis", "O Tempo de Uso, nos ajustes do aparelho, limita o tempo de uso do app e pode bloquear compras. O recurso Pedir para Comprar, do Compartilhamento Familiar, permite aprovar cada compra."),
 ("Apagar", "Ao apagar o app, tudo o que ele salvou é apagado.")], "Ajuda", "Para tirar dúvidas, relatar um problema ou denunciar algo impróprio para crianças, escreva para {email}."),
("es-419", "Español", "Privacidad y ayuda", "{app} no recopila ningún dato sobre ti ni sobre tus hijos. No hay cuenta, anuncios ni rastreo, y no tenemos servidor.", [
 ("Lo que queda en el dispositivo", "Qué piezas están en su lugar, el idioma elegido y si el sonido y la música están activados. No podemos verlo."),
 ("Voz", "Los nombres y los datos curiosos se leen con grabaciones hechas por computadora, guardadas en la app, o con la voz del propio dispositivo. Nada se envía por internet, y la app no usa el micrófono."),
 ("Compras", "Apple se encarga del pago. No recibimos tu nombre ni tus datos de pago."),
 ("Informes de fallas", "Si elegiste en la configuración del dispositivo compartir informes con los desarrolladores, Apple puede enviarnos informes técnicos. No contienen tu nombre."),
 ("Enlaces y compras", "Ambos están detrás de una pregunta para adultos."),
 ("Para madres y padres", "Tiempo en pantalla, en la configuración del dispositivo, limita cuánto se usa la app y puede bloquear las compras. Solicitar compra, en Compartir en familia, te permite aprobar cada compra."),
 ("Eliminar", "Al eliminar la app se elimina todo lo que guardó.")], "Ayuda", "Para hacer una pregunta, informar un problema o denunciar algo inapropiado para niños, escribe a {email}."),
("zh-Hant", "繁體中文", "隱私權與協助", "{app} 不會收集您或孩子的任何資料。沒有帳號、廣告或追蹤，我們也沒有伺服器。", [
 ("留在裝置上的資料", "哪些拼圖已放好、您選擇的語言，以及聲音和音樂是否開啟。我們看不到這些資料。"), ("語音", "名稱和小知識由 App 內的電腦合成錄音或裝置內建的語音朗讀。不會透過網路傳送任何內容，App 也不使用麥克風。"),
 ("購買", "付款由 Apple 處理。我們不會收到您的姓名或付款資料。"), ("當機報告", "如果您在裝置設定中選擇與開發者分享報告，Apple 可能會將技術報告傳給我們，其中不含您的姓名。"),
 ("連結與購買", "兩者都需要先通過給大人的問題。"), ("給家長", "裝置設定中的「螢幕使用時間」可限制 App 的使用時間，也能阻擋購買。「家人共享」中的「購買前詢問」可讓您逐筆批准購買。"),
 ("刪除", "刪除 App 就會刪除它儲存的所有資料。")], "協助", "如有疑問、要回報問題，或檢舉不適合兒童的內容，請寫信至 {email}。"),
("zh-Hans", "简体中文", "隐私与帮助", "{app} 不会收集您或孩子的任何数据。没有账号、广告或跟踪，我们也没有服务器。", [
 ("留在设备上的数据", "哪些拼图已放好、您选择的语言，以及声音和音乐是否开启。我们看不到这些数据。"), ("语音", "名称和小知识由 App 内的电脑合成录音或设备自带的语音朗读。不会通过网络发送任何内容，App 也不使用麦克风。"),
 ("购买", "付款由 Apple 处理。我们不会收到您的姓名或付款信息。"), ("崩溃报告", "如果您在设备设置中选择与开发者共享报告，Apple 可能会将技术报告发送给我们，其中不含您的姓名。"),
 ("链接与购买", "两者都需要先通过给大人的问题。"), ("给家长", "设备设置中的“屏幕使用时间”可以限制 App 的使用时长，也能阻止购买。“家人共享”中的“购买前询问”可让您逐笔批准购买。"),
 ("删除", "删除 App 就会删除它保存的所有数据。")], "帮助", "如有疑问、要反馈问题，或举报不适合儿童的内容，请写信至 {email}。"),
("ru", "Русский", "Конфиденциальность и помощь", "{app} не собирает никаких данных о вас и вашем ребёнке. Нет аккаунта, рекламы и слежки, и у нас нет сервера.", [
 ("Что остаётся на устройстве", "Какие кусочки уже на месте, выбранный язык и включены ли звук и музыка. Мы этого не видим."), ("Голос", "Названия и факты звучат в записях, созданных компьютером и хранящихся в приложении, или их читает голос самого устройства. Ничего не передаётся через интернет, и приложение не использует микрофон."),
 ("Покупки", "Оплату проводит Apple. Мы не получаем ваше имя и платёжные данные."), ("Отчёты о сбоях", "Если в настройках устройства вы разрешили делиться отчётами с разработчиками, Apple может присылать нам технические отчёты. В них нет вашего имени."),
 ("Ссылки и покупки", "И то и другое открывается только после вопроса для взрослых."), ("Родителям", "«Экранное время» в настройках устройства ограничивает время в приложении и может запретить покупки. «Попросить купить» в «Семейном доступе» позволяет одобрять каждую покупку."),
 ("Удаление", "Вместе с приложением удаляется всё, что оно сохранило.")], "Помощь", "Чтобы задать вопрос, сообщить о проблеме или о чём-то неподходящем для детей, напишите на {email}.")]),
"preluz": ("Preluz", [
("en", "English", "Privacy and help", "{app} does not collect any personal data. There is no account, advertising or tracking, and we run no server.", [
 ("What stays on your phone", "The tradition and city you choose, the prayers you mark, your journeys, remembrance days and the prayers you write. We cannot see any of it."),
 ("Backups", "If you back up your phone, Apple or Google may keep a copy under their own terms. On Android this happens only when the backup is end-to-end encrypted."),
 ("Invitations", "An invitation contains the words you wrote. It travels through the messaging app you choose, and anyone who receives it can read it."),
 ("Purchases", "Apple or Google handles the payment. We do not receive your name or payment details."),
 ("Crash reports", "If you chose in your phone’s settings to share reports with app developers, we may receive technical reports. They do not contain your name or your prayers."),
 ("Permissions", "Notifications, and only if you turn on reminders. The app never asks for your location."),
 ("Deleting", "Open Settings in the app and choose “Erase everything on this phone”, or delete the app.")], "Help", "Questions, problems, or a mistake in a prayer? Write to {email}."),
("pt-BR", "Português", "Privacidade e ajuda", "O {app} não coleta nenhum dado pessoal. Não há conta, anúncios nem rastreamento, e não temos servidor.", [
 ("O que fica no seu celular", "A tradição e a cidade que você escolhe, as orações que marca, suas jornadas, os dias de lembrança e as orações que escreve. Não temos acesso a nada disso."),
 ("Backups", "Se você faz backup do celular, a Apple ou o Google pode guardar uma cópia conforme seus próprios termos. No Android, isso só acontece quando o backup tem criptografia de ponta a ponta."),
 ("Convites", "O convite contém as palavras que você escreveu. Ele passa pelo app de mensagens que você escolher, e quem o receber pode ler."),
 ("Compras", "A Apple ou o Google cuida do pagamento. Não recebemos seu nome nem seus dados de pagamento."),
 ("Relatórios de falhas", "Se você escolheu, nos ajustes do celular, compartilhar relatórios com desenvolvedores, podemos receber relatórios técnicos. Eles não contêm seu nome nem suas orações."),
 ("Permissões", "Notificações, e somente se você ativar os lembretes. O app nunca pede sua localização."),
 ("Apagar", "Abra Ajustes no app e escolha “Apagar tudo neste celular”, ou apague o app.")], "Ajuda", "Dúvidas, problemas ou um erro em alguma oração? Escreva para {email}."),
("es-419", "Español", "Privacidad y ayuda", "{app} no recopila ningún dato personal. No hay cuenta, anuncios ni rastreo, y no tenemos servidor.", [
 ("Lo que queda en tu teléfono", "La tradición y la ciudad que eliges, las oraciones que marcas, tus caminos, los días para recordar y las oraciones que escribes. No podemos ver nada de eso."),
 ("Copias de seguridad", "Si haces una copia de seguridad del teléfono, Apple o Google puede guardar una copia según sus propios términos. En Android esto solo ocurre cuando la copia está cifrada de extremo a extremo."),
 ("Invitaciones", "Una invitación contiene las palabras que escribiste. Pasa por la app de mensajes que elijas, y quien la reciba puede leerla."),
 ("Compras", "Apple o Google se encarga del pago. No recibimos tu nombre ni tus datos de pago."),
 ("Informes de fallas", "Si elegiste en los ajustes del teléfono compartir informes con los desarrolladores, podemos recibir informes técnicos. No contienen tu nombre ni tus oraciones."),
 ("Permisos", "Notificaciones, y solo si activas los recordatorios. La app nunca pide tu ubicación."),
 ("Eliminar", "Abre Ajustes en la app y elige “Borrar todo en este teléfono”, o elimina la app.")], "Ayuda", "¿Preguntas, problemas o un error en una oración? Escribe a {email}."),
("ar", "العربية", "الخصوصية والمساعدة", "لا يجمع تطبيق {app} أي بيانات شخصية. لا حساب ولا إعلانات ولا تتبّع، وليس لدينا خادم.", [
 ("ما يبقى على هاتفك", "التقليد الديني والمدينة اللذان تختارهما، والصلوات التي تسجّلها، ورحلاتك، وأيام الذكرى، والأدعية التي تكتبها. لا يمكننا رؤية أي منها."),
 ("النسخ الاحتياطي", "إذا كنت تنسخ هاتفك احتياطيًا، فقد تحتفظ Apple أو Google بنسخة وفق شروطها. وعلى Android لا يحدث ذلك إلا إذا كانت النسخة مشفّرة من طرف إلى طرف."),
 ("الدعوات", "تحتوي الدعوة على الكلمات التي كتبتها. وتمر عبر تطبيق المراسلة الذي تختاره، ويمكن لكل من يستلمها قراءتها."),
 ("المشتريات", "تتولى Apple أو Google الدفع. لا يصلنا اسمك ولا بيانات الدفع."),
 ("تقارير الأعطال", "إذا اخترت في إعدادات هاتفك مشاركة التقارير مع المطورين، فقد تصلنا تقارير تقنية لا تحتوي على اسمك ولا على أدعيتك."),
 ("الأذونات", "الإشعارات فقط، وفقط إذا فعّلت التذكيرات. لا يطلب التطبيق موقعك أبدًا."),
 ("الحذف", "افتح الإعدادات في التطبيق واختر «احذف كل شيء على هذا الهاتف»، أو احذف التطبيق.")], "المساعدة", "لديك سؤال أو مشكلة أو وجدت خطأ في دعاء؟ اكتب إلى {email}.")]),
"nestpaper": ("Nestpaper", [
("en", "English", "Privacy and help", "{app} does not collect any data about you or your family. There is no account, advertising or tracking, and we run no server.", [
 ("What stays on your iPhone", "Your paper’s name, the family names, your stories and copies of the photos you picked. We cannot see any of it."),
 ("Photos", "The app only sees the photos you pick, never your whole library. It removes the place where they were taken from its copies. Finding faces, so that nobody is cropped out, happens on the iPhone."),
 ("Printing and sending", "When you print or send a PDF, it goes only where you send it."),
 ("Backups", "If you back up your iPhone, Apple may keep a copy under its own terms."),
 ("Purchases", "Apple handles the payment. We do not receive your name or payment details."),
 ("Crash reports", "If you chose in your iPhone’s settings to share reports with app developers, Apple may send us technical reports. They do not contain your name, photos or stories."),
 ("Deleting", "You can delete a story or an issue in the app. Deleting the app deletes everything it saved.")], "Help", "Questions or problems? Write to {email}."),
("pt-BR", "Português", "Privacidade e ajuda", "O {app} não coleta nenhum dado sobre você nem sobre sua família. Não há conta, anúncios nem rastreamento, e não temos servidor.", [
 ("O que fica no seu iPhone", "O nome do jornal, os nomes da família, suas histórias e cópias das fotos que você escolheu. Não temos acesso a nada disso."),
 ("Fotos", "O app só vê as fotos que você escolhe, nunca a fototeca inteira. Ele remove das cópias o local onde foram tiradas. A busca por rostos, para que ninguém fique cortado, acontece no iPhone."),
 ("Imprimir e enviar", "Quando você imprime ou envia um PDF, ele vai somente para onde você o mandar."),
 ("Backups", "Se você faz backup do iPhone, a Apple pode guardar uma cópia conforme seus próprios termos."),
 ("Compras", "A Apple cuida do pagamento. Não recebemos seu nome nem seus dados de pagamento."),
 ("Relatórios de falhas", "Se você escolheu, nos ajustes do iPhone, compartilhar relatórios com desenvolvedores, a Apple pode nos enviar relatórios técnicos. Eles não contêm seu nome, suas fotos nem suas histórias."),
 ("Apagar", "Você pode apagar uma notícia ou uma edição no app. Ao apagar o app, tudo o que ele salvou é apagado.")], "Ajuda", "Dúvidas ou problemas? Escreva para {email}."),
("es-419", "Español", "Privacidad y ayuda", "{app} no recopila ningún dato sobre ti ni sobre tu familia. No hay cuenta, anuncios ni rastreo, y no tenemos servidor.", [
 ("Lo que queda en tu iPhone", "El nombre del periódico, los nombres de la familia, tus historias y copias de las fotos que elegiste. No podemos ver nada de eso."),
 ("Fotos", "La app solo ve las fotos que eliges, nunca toda tu fototeca. Quita de sus copias el lugar donde se tomaron. La búsqueda de rostros, para que nadie quede cortado, ocurre en el iPhone."),
 ("Imprimir y enviar", "Cuando imprimes o envías un PDF, va solo a donde tú lo mandas."),
 ("Copias de seguridad", "Si haces una copia de seguridad del iPhone, Apple puede guardar una copia según sus propios términos."),
 ("Compras", "Apple se encarga del pago. No recibimos tu nombre ni tus datos de pago."),
 ("Informes de fallas", "Si elegiste en la configuración del iPhone compartir informes con los desarrolladores, Apple puede enviarnos informes técnicos. No contienen tu nombre, tus fotos ni tus historias."),
 ("Eliminar", "Puedes eliminar una noticia o una edición en la app. Al eliminar la app se elimina todo lo que guardó.")], "Ayuda", "¿Preguntas o problemas? Escribe a {email}.")])}
AGE = {
"en": ("Age range", "In places where the law asks for it, such as some US states, the iPhone may share your age range with the app, for example 13 to 15. The app does not store it or send it to us, and it works the same for every age. You can change this in Settings, under your name, in Personal Information."),
"pt-BR": ("Faixa etária", "Onde a lei exige, como em alguns estados dos EUA, o iPhone pode informar ao app a sua faixa etária, por exemplo, de 13 a 15 anos. O app não a guarda nem a envia para nós, e funciona igual para todas as idades. Você pode mudar isso nos Ajustes, no seu nome, em Informações Pessoais."),
"es-419": ("Rango de edad", "Donde la ley lo exige, como en algunos estados de EE. UU., el iPhone puede compartir con la app tu rango de edad, por ejemplo, de 13 a 15 años. La app no lo guarda ni nos lo envía, y funciona igual para todas las edades. Puedes cambiarlo en Configuración, en tu nombre, en Información personal."),
"zh-Hant": ("年齡範圍", "在法律要求的地區（例如美國部分州），iPhone 可能會與 App 分享你的年齡範圍，例如 13 至 15 歲。App 不會儲存，也不會傳送給我們；所有年齡的使用方式都一樣。你可以在「設定」中點選你的姓名，再到「個人資訊」更改。"),
"zh-Hans": ("年龄范围", "在法律要求的地区（例如美国部分州），iPhone 可能会与 App 共享你的年龄范围，例如 13 至 15 岁。App 不会保存，也不会发送给我们；所有年龄的使用方式都一样。你可以在“设置”中点按你的姓名，再到“个人信息”更改。"),
"ru": ("Возрастной диапазон", "Там, где этого требует закон, например в некоторых штатах США, iPhone может сообщить приложению возрастной диапазон, например от 13 до 15 лет. Приложение не сохраняет его и не отправляет нам, и работает одинаково для любого возраста. Это можно изменить в Настройках: ваше имя, затем «Личная информация»."),
"ar": ("الفئة العمرية", "حيث يشترط القانون ذلك، كما في بعض الولايات الأمريكية، قد يشارك iPhone فئتك العمرية مع التطبيق، مثل ١٣ إلى ١٥ سنة. لا يحفظها التطبيق ولا يرسلها إلينا، ويعمل بالطريقة نفسها لكل الأعمار. يمكنك تغيير ذلك في الإعدادات، تحت اسمك، في المعلومات الشخصية.")}
for slug in P:
    for c, *rest in P[slug][1]: rest[3].insert(-1, AGE[c])  # before the last item, about deleting
CSS = "body{font:18px/1.6 system-ui,sans-serif;max-width:42rem;margin:0 auto;padding:1.5rem;color:#1b2138;background:#fbfbfd}h1{font-size:1.9rem;margin:.5rem 0}h2{font-size:1.5rem;margin-top:3rem}h3{font-size:1.05rem;margin:1.4rem 0 .2rem}p{margin:.2rem 0}nav a{display:inline-block;padding:.5rem .8rem .5rem 0}a{color:#2b3a73}@media(prefers-color-scheme:dark){body{background:#10142a;color:#e6e8f3}a{color:#b5c2f5}}"
e = html.escape; ready = bool(WHO and "@" in EMAIL); mail = f'<a href="mailto:{e(EMAIL)}">{e(EMAIL)}</a>' if ready else "[support email]"
def page(title, body): return f'<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'"><title>{e(title)}</title><style>{CSS}</style><body>{body}</body></html>\n'
def save(p, t):
    left = re.findall(r"\{\w*\}|\[(?:name|support email)\]", t.split("</style>")[1])
    if ready and left: sys.exit(f"{p}: unfilled placeholder {left}")
    os.makedirs(os.path.dirname(p) or ".", exist_ok=True); open(p, "w", encoding="utf8", newline="\n").write(t)
for slug, (app, langs) in P.items():
    assert len({len(l[4]) for l in langs}) == 1, slug
    b = f"<h1>{e(app)}</h1><nav>" + "".join(f'<a href="#{c}" lang="{c}">{e(n)}</a>' for c, n, *_ in langs) + "</nav>"
    for c, n, title, line, items, hh, ht in langs:
        b += f'<section id="{c}" lang="{c}" dir="{"rtl" if c == "ar" else "ltr"}"><h2>{e(title)}</h2><p>{e(line.format(app=app))}</p>' + "".join(f"<h3>{e(h)}</h3><p>{e(t)}</p>" for h, t in items) + f"<h3>{e(hh)}</h3><p>{e(ht).replace('{email}', mail)}</p></section>"
    save(f"{slug}/index.html", page(f"{app}: privacy and help", b + f"<p><small>{e(WHO or '[name]')} · {UPDATED.get(slug, "28 December 2026")}</small></p>"))
save("index.html", page("Apps", "<h1>Apps</h1>" + "".join(f'<p><a href="{s}/">{e(a)}: privacy and help</a></p>' for s, (a, _) in P.items())))
print("pages built" if ready else "NOT READY TO PUBLISH: fill in WHO and EMAIL in build.py"); sys.exit(not ready)
