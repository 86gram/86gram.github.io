"""86GRAM 공개 페이지 만들기 — python3 build.py → index.html, privacy/index.html
앱을 더하려면 apps.json에 한 묶음을 더하고 다시 실행한다. 그 앱이 아래 「공통」에서 벗어나는 일(마이크·YouTube·알림·로그인 등)을 하면
other 칸에 적고, 공통 글로 다룰 수 없으면 공통 글도 고친다. 공통 글을 고치면 UPDATED를 바꾼다."""
import json, html, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
UPDATED = {'ko': '2026년 12월 11일', 'en': 'December 11, 2026', 'ja': '2026年12月11日'}
MAIL = '86gramsoft@gmail.com'
apps = json.load(open('apps.json'))
E = html.escape
G = {'ko': ('https://policies.google.com/privacy', 'Google 개인정보처리방침', 'https://policies.google.com/technologies/partner-sites', 'Google 파트너 사이트에서의 데이터 사용'),
     'en': ('https://policies.google.com/privacy', 'Google Privacy Policy', 'https://policies.google.com/technologies/partner-sites', 'How Google uses information from sites or apps that use its services'),
     'ja': ('https://policies.google.com/privacy', 'Google プライバシーポリシー', 'https://policies.google.com/technologies/partner-sites', 'Google のサービスを使用するサイトやアプリから収集した情報の Google による使用')}
T = {
'ko': dict(h1='개인정보 처리방침', meta=f'개발: 86GRAM · 시행일: {UPDATED["ko"]}', body=[
 ('', '86GRAM(이하 「개발자」)은 개발자가 만든 앱을 쓰는 분의 개인정보를 소중히 여깁니다. 이 방침은 아래 「앱별 내용」에 있는 앱(이하 「앱」)에 함께 적용됩니다. 앱마다 쓰는 기능이 달라, 각 앱에 해당하는 항목은 「앱별 내용」에 적었습니다.'),
 ('1. 개발자가 모으는 정보', '앱에는 회원 가입·로그인이 없고, 개발자는 이름·이메일·연락처 같은 개인정보를 모으지 않습니다. 개발자가 운영하는 서버도 없습니다.'),
 ('2. 기기 안에만 저장하는 정보', '앱의 기록·설정·구매 여부는 쓰는 분의 기기 안에만 저장되며 개발자에게 보내지지 않습니다. 앱을 지우면 함께 지워집니다. 앱마다 저장하는 내용은 「앱별 내용」을 확인해 주세요.'),
 ('3. 광고 (Google AdMob)', '광고가 있는 앱은 무료로 제공하기 위해 Google AdMob 광고를 보여 줍니다. 광고를 보여 주기 위해 Google이 기기의 광고 식별자(Android 광고 ID 등), 기기·운영체제 정보, IP 주소, 광고를 보거나 누른 기록 같은 정보를 모을 수 있습니다. 맞춤 광고 여부는 「앱별 내용」에 적었습니다. Google이 정보를 다루는 방식은 {g1}과 {g2}을 확인해 주세요. Android에서는 기기 설정에서 광고 ID를 지우거나 재설정할 수 있습니다.'),
 ('4. 앱 안 결제', '앱 안 결제는 Google Play 또는 Apple App Store가 처리합니다. 결제 수단 등 결제 정보는 개발자에게 전달되지 않으며, 개발자는 구매가 이루어졌는지만 확인합니다.'),
 ('5. 오류 알리기·문의 메일', '오류 알리기나 문의는 쓰는 분의 메일 앱으로 보냅니다. 이때 개발자는 보낸 분의 이메일 주소와 적어 주신 내용을 받으며, 이를 답장과 앱을 고치는 데에만 씁니다. 처리가 끝나면 필요한 기간이 지난 뒤 지웁니다.'),
 ('6. 어린이', '앱은 13세 미만 어린이를 주된 대상으로 하지 않으며, 개발자는 어린이의 개인정보를 일부러 모으지 않습니다.'),
 ('7. 바뀌는 경우', '이 방침이 바뀌거나 앱이 더해지면 이 페이지에 알리고 시행일을 고칩니다.'),
 ('8. 문의', '이메일: {mail}')],
 apps='9. 앱별 내용', cols=('저장하는 내용', '광고', '앱 안 결제', '오류 알리기·문의', '그 밖의 정보 처리'), since='적용일'),
'en': dict(h1='Privacy Policy', meta=f'Developer: 86GRAM · Effective: {UPDATED["en"]}', body=[
 ('', '86GRAM (“we”) respects the privacy of people who use our apps. This policy applies to every app listed under “App details” below (each, the “App”). Because each app uses different features, the items that apply to each app are listed under “App details.”'),
 ('1. Information we collect', 'The App has no sign-up or login, and we do not collect personal information such as your name, email address, or phone number. We do not run any servers for the App.'),
 ('2. Information stored only on your device', 'The App’s records, settings, and purchase status are stored only on your device and are never sent to us. They are deleted when you delete the App. See “App details” for what each app stores.'),
 ('3. Advertising (Google AdMob)', 'Apps with ads show ads from Google AdMob to stay free. To serve ads, Google may collect information such as your device’s advertising identifier (for example, the Android advertising ID), device and operating system information, IP address, and ad views and clicks. Whether ads are personalized is listed under “App details.” For how Google handles this information, see the {g1} and {g2}. On Android, you can delete or reset your advertising ID in your device settings.'),
 ('4. In-app purchases', 'In-app purchases are processed by Google Play or the Apple App Store. Payment details are not shared with us; we only confirm whether a purchase was made.'),
 ('5. Issue reports and support emails', 'Issue reports and support requests are sent from your own email app. We receive your email address and what you write, and use them only to reply and to fix the App. We delete them after they are no longer needed.'),
 ('6. Children', 'The App is not directed primarily at children under 13, and we do not knowingly collect personal information from children.'),
 ('7. Changes', 'If this policy changes or an app is added, we will post the update on this page and revise the effective date.'),
 ('8. Contact', 'Email: {mail}')],
 apps='9. App details', cols=('Stored on device', 'Ads', 'In-app purchase', 'Issue reports and contact', 'Other data handling'), since='Applies from'),
'ja': dict(h1='プライバシーポリシー', meta=f'開発：86GRAM ・ 施行日：{UPDATED["ja"]}', body=[
 ('', '86GRAM（以下「開発者」）は、開発者のアプリをご利用の方の個人情報を大切にします。本ポリシーは、下記「アプリ別の内容」に掲載するアプリ（以下「本アプリ」）に共通して適用されます。アプリごとに使う機能が異なるため、各アプリに該当する項目は「アプリ別の内容」に記載しています。'),
 ('1. 開発者が収集する情報', '本アプリには会員登録・ログインがなく、開発者はお名前・メールアドレス・電話番号などの個人情報を収集しません。開発者が運営するサーバーもありません。'),
 ('2. 端末内にのみ保存する情報', '本アプリの記録・設定・購入状態は、ご利用の端末内にのみ保存され、開発者に送信されることはありません。本アプリを削除すると一緒に削除されます。アプリごとに保存する内容は「アプリ別の内容」をご確認ください。'),
 ('3. 広告（Google AdMob）', '広告のあるアプリは、無料で提供するため Google AdMob の広告を表示します。広告の表示のため、Google が端末の広告識別子（Android の広告 ID など）、端末・OS の情報、IP アドレス、広告の表示・タップの記録などの情報を収集することがあります。パーソナライズの有無は「アプリ別の内容」に記載しています。Google による情報の取り扱いについては、{g1}および{g2}をご確認ください。Android では、端末の設定から広告 ID を削除またはリセットできます。'),
 ('4. アプリ内課金', 'アプリ内課金は Google Play または Apple App Store が処理します。お支払い方法などの決済情報は開発者に提供されず、開発者は購入の有無のみを確認します。'),
 ('5. 誤りのお知らせ・お問い合わせメール', '誤りのお知らせやお問い合わせは、ご利用の方のメールアプリから送信されます。開発者は送信者のメールアドレスと記入内容を受け取り、返信と本アプリの修正にのみ使用します。不要になった時点で削除します。'),
 ('6. お子さま', '本アプリは13歳未満のお子さまを主な対象としておらず、開発者がお子さまの個人情報を意図して収集することはありません。'),
 ('7. 変更', '本ポリシーを変更する場合やアプリを追加する場合は、このページでお知らせし、施行日を改めます。'),
 ('8. お問い合わせ', 'メール：{mail}')],
 apps='9. アプリ別の内容', cols=('端末内に保存する内容', '広告', 'アプリ内課金', '誤りのお知らせ・お問い合わせ', 'その他の情報の取り扱い'), since='適用日'),
}
CSS = '''body{font-family:-apple-system,BlinkMacSystemFont,"Apple SD Gothic Neo","Hiragino Sans","Noto Sans KR","Noto Sans JP",sans-serif;line-height:1.7;color:#2a2522;background:#f7f3ec;margin:0}
main{max-width:760px;margin:0 auto;padding:32px 20px 64px}nav{display:flex;gap:12px;margin-bottom:24px;flex-wrap:wrap}
nav a{color:#a8432a;text-decoration:none;border:1px solid #e0d6c8;border-radius:999px;padding:4px 14px;background:#fff}
section{background:#fff;border:1px solid #e8dfd2;border-radius:16px;padding:8px 24px 20px;margin-bottom:28px}
h1{font-size:1.4rem;margin:20px 0 4px}h2{font-size:1.05rem;margin:24px 0 6px}h3{font-size:1rem;margin:18px 0 6px}p,li,td,th{font-size:.95rem}
.meta{color:#7a6f66;font-size:.9rem;margin:0 0 8px}a{color:#a8432a}table{border-collapse:collapse;width:100%}
th,td{border:1px solid #eee4d6;padding:6px 10px;text-align:left;vertical-align:top}th{width:34%;background:#faf6f0;font-weight:600}'''
def sec(l):
    t = T[l]; g = G[l]
    links = {'g1': f'<a href="{g[0]}">{g[1]}</a>', 'g2': f'<a href="{g[2]}">{g[3]}</a>', 'mail': f'<a href="mailto:{MAIL}">{MAIL}</a>'}
    out = [f'<section id="{l}" lang="{l}"><h1>{t["h1"]}</h1><p class="meta">{t["meta"]}</p>']
    for h, p in t['body']:
        if h: out.append(f'<h2>{h}</h2>')
        out.append('<p>' + E(p).replace('{g1}', links['g1']).replace('{g2}', links['g2']).replace('{mail}', links['mail']) + '</p>')
    out.append(f'<h2>{t["apps"]}</h2>')
    for a in apps:
        rows = ''.join(f'<tr><th>{c}</th><td>{E(a[k][l])}</td></tr>' for c, k in zip(t['cols'], ('stored', 'ads', 'purchase', 'report', 'other')))
        out.append(f'<h3 id="{a["id"]}-{l}">{E(a["name"][l])}</h3><table>{rows}<tr><th>{t["since"]}</th><td>{a["since"]}</td></tr></table>')
    out.append('</section>')
    return ''.join(out)
os.makedirs('privacy', exist_ok=True)
open('privacy/index.html', 'w').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>개인정보 처리방침 · Privacy Policy · プライバシーポリシー — 86GRAM</title><style>{CSS}</style></head><body><main>
<nav><a href="#ko">한국어</a><a href="#en">English</a><a href="#ja">日本語</a></nav>{sec("ko")}{sec("en")}{sec("ja")}</main></body></html>
''')
open('index.html', 'w').write(f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>86GRAM</title><style>{CSS}</style></head><body><main><section><h1>86GRAM</h1>
<p><a href="privacy/">개인정보 처리방침 · Privacy Policy · プライバシーポリシー</a></p>
<p>문의 · Contact · お問い合わせ: <a href="mailto:{MAIL}">{MAIL}</a></p></section></main></body></html>
''')
print('ok', len(apps), 'apps')
