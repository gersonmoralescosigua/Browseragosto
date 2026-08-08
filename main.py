from document_loader import DocumentLoader
from tokenizer import HTMLTokenizer
from lexer import HTMLLexer
from tree_builder import TreeBuilder
from browser import Browser

loader = DocumentLoader()

html = loader.load("resources/index.html")

tokens = HTMLTokenizer().tokenize(html)

lexer_tokens = HTMLLexer().analyze(tokens)

dom = TreeBuilder().build(lexer_tokens)

browser = Browser()
browser.display(dom)