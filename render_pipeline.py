from dom import Element


class RenderPipeline:
    """
    Coordina las tres etapas finales del pipeline:

        Render Tree  ->  Layout  ->  Paint

    Mantiene banderas de invalidacion ("dirty flags") para
    que una mutacion solo vuelva a ejecutar las etapas que
    realmente se ven afectadas. Esto es lo que permite
    distinguir un Repaint de un Reflow.
    """

    # Propiedades que, al cambiar, obligan a recalcular
    # posiciones y dimensiones (es decir, provocan Reflow).
    LAYOUT_PROPERTIES = {
        "font-size",
        "width",
        "height",
        "display"
    }

    def __init__(
        self,
        dom,
        cssom,
        style_resolver,
        render_tree_builder,
        layout_engine,
        painter
    ):

        self.dom = dom
        self.cssom = cssom

        self.style_resolver = style_resolver
        self.render_tree_builder = render_tree_builder
        self.layout_engine = layout_engine
        self.painter = painter

        self.render_tree = None

        # =========================
        # BANDERAS DE INVALIDACION
        # =========================

        self.render_tree_dirty = True
        self.style_dirty = False
        self.layout_dirty = True
        self.paint_dirty = True

        # Contadores didacticos
        self.cycles = {
            "render_tree": 0,
            "style": 0,
            "layout": 0,
            "paint": 0
        }


    # =============================================
    # INVALIDACION
    # =============================================

    def invalidate_dom(self):
        """
        Mutacion estructural del DOM (textContent, innerHTML).

            DOM Mutation -> Render Tree -> Layout -> Paint
        """

        print("[PIPELINE] DOM mutado -> Render Tree invalidado")

        self.render_tree_dirty = True
        self.layout_dirty = True
        self.paint_dirty = True


    def invalidate_style(self, property_name=None):
        """
        Mutacion de estilo (element.style.color = "red").

        Si la propiedad afecta geometria  -> Reflow + Repaint.
        Si solo afecta apariencia         -> Repaint.
        """

        # "display" agrega o quita nodos del Render Tree,
        # por lo tanto no basta con recalcular estilos.
        if property_name == "display":
            self.invalidate_dom()
            return

        self.style_dirty = True
        self.paint_dirty = True

        if property_name in self.LAYOUT_PROPERTIES:

            self.layout_dirty = True

            print(
                "[PIPELINE] Estilo mutado (" +
                str(property_name) +
                ") -> afecta Layout"
            )

        else:

            print(
                "[PIPELINE] Estilo mutado (" +
                str(property_name) +
                ") -> solo afecta Paint"
            )


    # =============================================
    # CICLO DE RENDERIZADO
    # =============================================

    def render(self):

        if not (
            self.render_tree_dirty or
            self.style_dirty or
            self.layout_dirty or
            self.paint_dirty
        ):
            print("[PIPELINE] Sin cambios: no se ejecuta ningun ciclo")
            return

        print("[PIPELINE] --- inicio del ciclo ---")


        # =========================
        # RENDER TREE
        # =========================

        if self.render_tree_dirty:

            self.render_tree = self.render_tree_builder.build(
                self.dom,
                self.cssom
            )

            self.render_tree_dirty = False
            self.style_dirty = False

            self.cycles["render_tree"] += 1

            print(
                "[PIPELINE] Render Tree construido  (#" +
                str(self.cycles["render_tree"]) +
                ")"
            )


        # =========================
        # STYLE RECALC
        # =========================

        elif self.style_dirty:

            self._recalculate_styles(self.render_tree)

            self.style_dirty = False

            self.cycles["style"] += 1

            print(
                "[PIPELINE] Computed Styles recalculados  (#" +
                str(self.cycles["style"]) +
                ")"
            )


        # =========================
        # LAYOUT (REFLOW)
        # =========================

        if self.layout_dirty:

            self.layout_engine.layout(self.render_tree)

            self.layout_dirty = False

            self.cycles["layout"] += 1

            print(
                "[PIPELINE] REFLOW  - Layout ejecutado  (#" +
                str(self.cycles["layout"]) +
                ")"
            )

        else:

            print("[PIPELINE] Layout omitido (no hubo Reflow)")


        # =========================
        # PAINT (REPAINT)
        # =========================

        if self.paint_dirty:

            self.painter.paint(self.render_tree)

            self.paint_dirty = False

            self.cycles["paint"] += 1

            print(
                "[PIPELINE] REPAINT - Paint ejecutado   (#" +
                str(self.cycles["paint"]) +
                ")"
            )

        print("[PIPELINE] --- fin del ciclo ---\n")


    # =============================================
    # RECALCULO DE ESTILOS SOBRE EL RENDER TREE
    # =============================================

    def _recalculate_styles(self, node):
        """
        Vuelve a resolver el Computed Style de cada nodo
        sin reconstruir el arbol, conservando las cajas de
        Layout ya calculadas.
        """

        if isinstance(node.element, Element):

            node.style = self.style_resolver.resolve(
                node.element,
                self.cssom
            )

        for child in node.children:
            self._recalculate_styles(child)
