from network_loader import NetworkLoader

from tokenizer import HTMLTokenizer
from lexer import HTMLLexer
from tree_builder import TreeBuilder

from style_discovery import StyleDiscovery
from url_resolver import URLResolver
from css_parser import CSSParser

from style_resolver import StyleResolver
from render_tree_builder import RenderTreeBuilder
from layout_engine import LayoutEngine

from render_browser import RenderBrowser
from render_pipeline import RenderPipeline


# =============================================
# URL DE LA PAGINA
# =============================================

url = "https://tn-p.github.io/mini-ecommerce-website/"


print("=== MINIBROWSER HTTPS ===")
print("URL:", url)


# =============================================
# 1. NETWORK LOADER
# =============================================

network = NetworkLoader()


# =============================================
# 2. DESCARGAR HTML
# =============================================

print("\n=== DESCARGANDO HTML ===")

html_response = network.load(
    url
)


if html_response.status != 200:

    print(
        "[ERROR] No fue posible cargar HTML:",
        html_response.status,
        html_response.reason
    )

    raise SystemExit


print(
    "[HTML]",
    html_response.status,
    html_response.reason
)

print(
    "[HTML] Content-Type:",
    html_response.headers.get(
        "content-type"
    )
)


html_source = html_response.body.decode(
    "utf-8",
    errors="replace"
)


# =============================================
# 3. HTML -> DOM
# =============================================

tokens = HTMLTokenizer().tokenize(
    html_source
)

lexer_tokens = HTMLLexer().analyze(
    tokens
)

dom = TreeBuilder().build(
    lexer_tokens
)


print(
    "[DOM] Documento construido correctamente."
)


# =============================================
# 4. DESCUBRIR CSS
# =============================================

style_discovery = StyleDiscovery()

stylesheets = style_discovery.discover(
    dom
)


print(
    "[CSS] Hojas encontradas:",
    stylesheets
)


# =============================================
# 5. DESCARGAR CSS
# =============================================

url_resolver = URLResolver()

cssom = None


for stylesheet in stylesheets:

    css_url = url_resolver.resolve(
        url,
        stylesheet
    )


    print(
        "\n[CSS] Descargando:",
        css_url
    )


    css_response = network.load(
        css_url
    )


    if css_response.status != 200:

        print(
            "[CSS] Error:",
            css_response.status,
            css_response.reason
        )

        continue


    print(
        "[CSS] Content-Type:",
        css_response.headers.get(
            "content-type"
        )
    )


    css_source = css_response.body.decode(
        "utf-8",
        errors="replace"
    )


    cssom = CSSParser().parse(
        css_source
    )


    print(
        "[CSSOM] Construido correctamente."
    )


if cssom is None:

    print(
        "[ERROR] No fue posible construir CSSOM."
    )

    raise SystemExit


# =============================================
# 6. CREAR VISOR
# =============================================

browser = RenderBrowser(
    width=800,
    height=600
)


# =============================================
# 7. COMPONENTES DEL RENDER PIPELINE
# =============================================

style_resolver = StyleResolver()

render_tree_builder = RenderTreeBuilder(
    style_resolver
)

layout_engine = LayoutEngine(
    width=800,
    height=600
)


# =============================================
# 8. RENDER PIPELINE
# =============================================

pipeline = RenderPipeline(
    dom=dom,
    cssom=cssom,
    style_resolver=style_resolver,
    render_tree_builder=render_tree_builder,
    layout_engine=layout_engine,
    painter=browser.painter
)


# =============================================
# 9. CONECTAR VISOR
# =============================================

browser.attach(
    pipeline
)


# =============================================
# 10. MOSTRAR PAGINA
# =============================================

print(
    "\n[RENDER] Dibujando ecommerce..."
)

browser.start()