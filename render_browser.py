import tkinter as tk

from dom import Element
from painter import Painter


class RenderBrowser:
    """
    Visor del MiniBrowser.

    Ya no pinta el DOM: recibe un RenderPipeline y le pide
    que ejecute un ciclo de renderizado cada vez que ocurre
    una interaccion capaz de mutar el documento.
    """

    def __init__(self, width=800, height=600):

        self.window = tk.Tk()

        self.window.title(
            "MiniBrowser EDU - CSSOM"
        )

        self.canvas = tk.Canvas(
            self.window,
            width=width,
            height=height,
            bg="white",
            highlightthickness=0
        )

        self.canvas.pack(
            fill="both",
            expand=True
        )

        self.painter = Painter(
            self.canvas
        )

        self.pipeline = None

        self.click_handlers = {}

        self.canvas.bind(
            "<Button-1>",
            self._handle_click
        )


    # =============================================
    # CONFIGURACION
    # =============================================

    def attach(self, pipeline):

        self.pipeline = pipeline


    def on_click(self, element_id, callback):
        """
        Registra un manejador de click sobre un elemento
        del documento (identificado por su id).
        """

        self.click_handlers[element_id] = callback


    def bind_key(self, key, callback):

        self.window.bind(
            key,
            lambda event: callback()
        )


    def after(self, delay_ms, callback):

        self.window.after(
            delay_ms,
            callback
        )


    # =============================================
    # EJECUCION
    # =============================================

    def start(self):

        # Primer ciclo: Render Tree + Layout + Paint
        self.pipeline.render()

        self.window.mainloop()


    # =============================================
    # HIT TESTING SOBRE EL RENDER TREE
    # =============================================

    def _handle_click(self, event):

        if self.pipeline is None:
            return

        if self.pipeline.render_tree is None:
            return

        node = self._hit_test(
            self.pipeline.render_tree,
            event.x,
            event.y
        )

        if node is None:
            return

        element_id = node.element.attributes.get("id")

        handler = self.click_handlers.get(element_id)

        if handler is None:
            return

        print(
            "\n[EVENTO] click sobre #" +
            str(element_id)
        )

        handler()

        # Las mutaciones producidas por el manejador ya
        # invalidaron el pipeline: aqui se dispara el
        # nuevo ciclo de renderizado.
        self.pipeline.render()


    def _hit_test(self, node, x, y):
        """
        Devuelve el nodo mas profundo cuya caja de Layout
        contiene el punto (x, y).
        """

        found = None

        if isinstance(node.element, Element):

            dentro_x = (
                node.x <= x <= node.x + node.width
            )

            dentro_y = (
                node.y <= y <= node.y + node.height
            )

            if dentro_x and dentro_y:
                found = node

        for child in node.children:

            result = self._hit_test(
                child,
                x,
                y
            )

            if result is not None:
                found = result

        return found
