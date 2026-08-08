from document_loader import DocumentLoader
from tokenizer import HTMLTokenizer
from lexer import HTMLLexer
from tree_builder import TreeBuilder
from dom_bridge import DOMBridge
from script_loader import ScriptLoader
from javascript_engine import JavaScriptEngine
from dom import Element


# =========================
# 1. CARGAR HTML
# =========================

loader = DocumentLoader()

html = loader.load("resources/index.html")


# =========================
# 2. CONSTRUIR DOM
# =========================

tokens = HTMLTokenizer().tokenize(html)

lexer_tokens = HTMLLexer().analyze(tokens)

dom = TreeBuilder().build(lexer_tokens)


# =========================
# 3. CREAR DOM BRIDGE
# =========================

bridge = DOMBridge(dom)


# =========================
# 4. MOSTRAR DOM ANTES
# =========================

print("=== DOM ANTES DE JAVASCRIPT ===")

print("titulo:",
      bridge.get_text_content("titulo"))

print("mensaje:",
      bridge.get_text_content("mensaje"))


# =========================
# 5. BUSCAR <script>
# =========================

script_src = None


def buscar_script(node):

    global script_src

    if isinstance(node, Element):

        if node.tag == "script":

            script_src = node.attributes.get("src")

            return

    for child in node.children:

        buscar_script(child)


buscar_script(dom)

print("\n=== SCRIPT ENCONTRADO ===")
print(script_src)


# =========================
# 6. CARGAR JAVASCRIPT
# =========================

script_loader = ScriptLoader()

javascript = script_loader.load(
    "resources/" + script_src
)


# =========================
# 7. CREAR QUICKJS
# =========================

engine = JavaScriptEngine(bridge)


# =========================
# 8. EJECUTAR JAVASCRIPT
# =========================

print("\n=== EJECUTANDO JAVASCRIPT ===")

engine.execute(javascript.source)


# =========================
# 9. COMPROBAR DOM
# =========================

print("\n=== DOM DESPUES DE JAVASCRIPT ===")

print("titulo:",
      bridge.get_text_content("titulo"))

print("mensaje:",
      bridge.get_text_content("mensaje"))