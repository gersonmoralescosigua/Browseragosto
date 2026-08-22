from document_loader import DocumentLoader
from tokenizer import HTMLTokenizer
from lexer import HTMLLexer
from tree_builder import TreeBuilder

from dom_bridge import DOMBridge
from script_loader import ScriptLoader
from javascript_engine import JavaScriptEngine

from style_discovery import StyleDiscovery
from css_loader import CSSLoader
from css_parser import CSSParser
from style_resolver import StyleResolver

from render_tree_builder import RenderTreeBuilder
from layout_engine import LayoutEngine
from render_browser import RenderBrowser


# Construir DOM
html = DocumentLoader().load("resources/index.html")
tokens = HTMLTokenizer().tokenize(html)
lexer_tokens = HTMLLexer().analyze(tokens)
dom = TreeBuilder().build(lexer_tokens)


# Construir CSSOM
stylesheets = StyleDiscovery().discover(dom)
css_source = CSSLoader().load(
    "resources/" + stylesheets[0]
)
cssom = CSSParser().parse(css_source.source)


# Conectar JavaScript con el DOM
bridge = DOMBridge(dom)

javascript = ScriptLoader().load(
    "resources/app.js"
)

engine = JavaScriptEngine(bridge)
engine.execute(javascript.source)


# Resolver estilos
resolver = StyleResolver()


# Construir Render Tree
render_tree = RenderTreeBuilder(
    resolver
).build(
    dom,
    cssom
)


# Calcular Layout
layout_engine = LayoutEngine(
    width=800,
    height=600
)

layout_engine.layout(render_tree)


# Paint
browser = RenderBrowser()
browser.display(render_tree)