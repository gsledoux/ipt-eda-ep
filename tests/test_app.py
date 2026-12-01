# Import do pacote e menu.

import ep
import ep.app


def test_importa_pacote():
    assert ep is not None


def test_instrucoes_menciona_veridia():
    assert "Verídia" in ep.app.instrucoes()