import quickjs


class JavaScriptEngine:

    def __init__(self, bridge):

        self.context = quickjs.Context()

        self.bridge = bridge


        # =========================
        # PYTHON -> JAVASCRIPT
        # =========================

        self.context.add_callable(
            "__python_console_log",
            self.console_log
        )

        self.context.add_callable(
            "__python_get_element_by_id",
            self.get_element_by_id
        )

        self.context.add_callable(
            "__python_get_text_content",
            self.get_text_content
        )

        self.context.add_callable(
            "__python_set_text_content",
            self.set_text_content
        )

        self.context.add_callable(
            "__python_set_style",
            self.set_style
        )


        # =========================
        # APIs DEL MINIBROWSER
        # =========================

        self.context.eval("""

            const console = {

                log: function(message) {

                    __python_console_log(
                        String(message)
                    );
                }
            };


            class ElementReference {

                constructor(id) {

                    this.id = id;


                    this.style = new Proxy({}, {

                        set: function(
                            target,
                            property,
                            value
                        ) {

                            __python_set_style(
                                id,
                                String(property),
                                String(value)
                            );

                            return true;
                        }
                    });
                }


                get textContent() {

                    return __python_get_text_content(
                        this.id
                    );
                }


                set textContent(value) {

                    __python_set_text_content(
                        this.id,
                        String(value)
                    );
                }
            }


            const document = {

                getElementById: function(id) {

                    const result =
                        __python_get_element_by_id(id);

                    if (result === null) {
                        return null;
                    }

                    return new ElementReference(id);
                }
            };

        """)


    def console_log(self, message):

        print(
            "[JS CONSOLE]",
            message
        )


    def get_element_by_id(
        self,
        element_id
    ):

        element = self.bridge.find_by_id(
            element_id
        )

        if element is not None:
            return element_id

        return None


    def get_text_content(
        self,
        element_id
    ):

        return self.bridge.get_text_content(
            element_id
        )


    def set_text_content(
        self,
        element_id,
        new_text
    ):

        return self.bridge.set_text_content(
            element_id,
            new_text
        )


    def set_style(
        self,
        element_id,
        property_name,
        value
    ):

        return self.bridge.set_style(
            element_id,
            property_name,
            value
        )


    def execute(self, source):

        return self.context.eval(
            source
        )