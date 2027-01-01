"""Public instructions independent of the family database and bot endpoints."""

from fastapi import APIRouter
from fastapi.responses import HTMLResponse, PlainTextResponse, Response

router = APIRouter()
ROOT = "https://pereklichka.agentspore.com/"


@router.get("/", response_class=HTMLResponse, include_in_schema=False)
def guide() -> str:
    return f"""<!doctype html>
<html lang="ru"><head>
<meta charset="utf-8">
<meta name="yandex-verification" content="43990bc000d5a737">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Семейная перекличка через Алису и Telegram — как настроить</title>
<meta name="description" content="Настройте ежедневную голосовую отметку близкого
через Алису. Получайте ответы в Telegram и узнавайте, если близкий не отметился вовремя.">
<link rel="canonical" href="{ROOT}">
<style>
body{{margin:0 auto;padding:2rem 1.25rem 4rem;max-width:38rem;color:#173b33;
font:1.125rem/1.6 system-ui,sans-serif;background:#faf9f2}}
h1{{line-height:1.12;font-size:clamp(2rem,6vw,3rem);overflow-wrap:anywhere}}
a{{color:#09594b}}li{{margin-bottom:1em}}
</style></head><body><main>
<h1>Семейная перекличка через Алису</h1>
<p>Близкий человек сам запускает навык на колонке и отвечает голосом.
Родственники получают отметку в Telegram. Если отметки к выбранному времени нет,
бот предупредит семью.</p>
<h2>Как начать</h2>
<ol>
<li><a href="https://t.me/PereklichkaAppBot">Откройте бота в Telegram</a> в личном чате.
Нажмите «Начать», затем «Добавить близкого».</li>
<li>Выберите время отметки и часовой пояс близкого. Проверьте данные и нажмите «Добавить».</li>
<li>Получите код привязки в боте. На колонке скажите «Алиса, запусти Семейную перекличку».
Следуйте подсказкам. Алиса спросит согласие на передачу ответов семье.</li>
<li>Для ежедневной отметки близкий снова запускает навык той же фразой.</li>
</ol>
<p>Держите код и приглашения в тайне. Перекличка не заменяет экстренную помощь.</p>
<a href="/privacy">Как обрабатываются данные</a>
</main></body></html>"""


@router.get("/robots.txt", include_in_schema=False)
def robots() -> PlainTextResponse:
    return PlainTextResponse(f"User-agent: *\nAllow: /\nSitemap: {ROOT}sitemap.xml\n")


@router.get("/sitemap.xml", include_in_schema=False)
def sitemap() -> Response:
    return Response(
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        f"<url><loc>{ROOT}</loc></url></urlset>",
        media_type="application/xml",
    )
