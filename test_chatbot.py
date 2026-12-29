import io
import json
import os
import unittest
from unittest.mock import patch

import chatbot


class ChatbotTest(unittest.TestCase):
    def test_busqueda_y_fuente(self):
        contexto = chatbot.preparar_contexto("devoluciones", chatbot.documentos)
        self.assertEqual(contexto["fuente"], "devoluciones.txt")

    def test_sin_coincidencia(self):
        self.assertIsNone(chatbot.preparar_contexto("garantía", chatbot.documentos))
        self.assertIsNone(chatbot.buscar("hola", []))

    @patch("chatbot.urlopen")
    def test_exportacion_simulada(self, abrir):
        abrir.return_value.__enter__.return_value = io.BytesIO("Texto de prueba".encode())
        self.assertEqual(chatbot.exportar_doc("id", "token-de-prueba"), "Texto de prueba")
        self.assertIn("/files/id/export?", abrir.call_args.args[0].full_url)

    @patch.dict(os.environ, {"OPENAI_API_KEY": "clave-de-prueba"})
    @patch("chatbot.urlopen")
    def test_respuesta_simulada(self, abrir):
        datos = {"output": [{"content": [{"type": "output_text", "text": "Respuesta"}]}]}
        abrir.return_value.__enter__.return_value = io.BytesIO(json.dumps(datos).encode())
        self.assertEqual(chatbot.responder_con_contexto({"referencia": "Texto"}), "Respuesta")

    def test_sin_contexto(self):
        self.assertIn("No encuentro", chatbot.responder_con_contexto(None))


if __name__ == "__main__":
    unittest.main()
