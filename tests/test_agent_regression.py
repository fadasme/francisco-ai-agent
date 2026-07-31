import sys
import unittest
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, "/Users/fadasme/AI-Projects/shared-core")

fake_langchain_chroma = ModuleType("langchain_chroma")


class _FakeChroma:
    def __init__(self, *args, **kwargs):
        pass

    def similarity_search(self, *args, **kwargs):
        return []


fake_langchain_chroma.Chroma = _FakeChroma
sys.modules["langchain_chroma"] = fake_langchain_chroma

fake_langchain_ollama = ModuleType("langchain_ollama")


class _FakeOllamaEmbeddings:
    def __init__(self, *args, **kwargs):
        pass


fake_langchain_ollama.OllamaEmbeddings = _FakeOllamaEmbeddings
sys.modules["langchain_ollama"] = fake_langchain_ollama

from agents.coordinator.src import main as coordinator
from agents.director.src import main as director_main


class AgentRegressionTests(unittest.TestCase):
    def setUp(self):
        self._original_load = coordinator.load
        self._original_update = coordinator.update
        self._original_architect = coordinator.architect
        self._original_backend = coordinator.backend
        self._original_frontend = coordinator.frontend
        self._original_qa = coordinator.qa
        self._original_devops = coordinator.devops
        self._original_technical = coordinator.technical
        self._original_strategist = coordinator.strategist
        self._original_director = coordinator.director

        coordinator.load = lambda: {}
        coordinator.update = lambda *args, **kwargs: None

        coordinator.architect = lambda q: {"response": f"architect:{q}", "sources": ["architect"]}
        coordinator.backend = lambda q: {"response": f"backend:{q}", "sources": ["backend"]}
        coordinator.frontend = lambda q: {"response": f"frontend:{q}", "sources": ["frontend"]}
        coordinator.qa = lambda q: {"response": f"qa:{q}", "sources": ["qa"]}
        coordinator.devops = lambda q: {"response": f"devops:{q}", "sources": ["devops"]}
        coordinator.technical = lambda q: {"response": f"technical:{q}", "sources": ["technical"]}
        coordinator.strategist = lambda q: {"response": f"strategist:{q}", "sources": ["strategist"]}
        coordinator.director = lambda q: {"response": f"director:{q}", "sources": ["director"]}

    def tearDown(self):
        coordinator.load = self._original_load
        coordinator.update = self._original_update
        coordinator.architect = self._original_architect
        coordinator.backend = self._original_backend
        coordinator.frontend = self._original_frontend
        coordinator.qa = self._original_qa
        coordinator.devops = self._original_devops
        coordinator.technical = self._original_technical
        coordinator.strategist = self._original_strategist
        coordinator.director = self._original_director

    def test_detect_intent_recognizes_architecture(self):
        self.assertEqual("architecture", coordinator.detect_intent("Necesito arquitectura de la solución"))

    def test_detect_intent_prefers_diagram_over_architecture_when_explicit(self):
        self.assertEqual("diagram", coordinator.detect_intent("Necesito un diagrama de arquitectura"))

    def test_detect_intent_recognizes_frontend(self):
        self.assertEqual("frontend", coordinator.detect_intent("Necesito frontend para la pantalla de login"))

    def test_detect_intent_recognizes_backend(self):
        self.assertEqual("backend", coordinator.detect_intent("Necesito backend para una API de login"))

    def test_detect_intent_recognizes_qa(self):
        self.assertEqual("qa", coordinator.detect_intent("Necesito QA y casos de prueba"))

    def test_detect_intent_recognizes_devops(self):
        self.assertEqual("devops", coordinator.detect_intent("Quiero revisar DevOps, CI/CD y despliegue"))

    def test_route_sends_architecture_to_architect_agent(self):
        result = coordinator.route("Necesito arquitectura para integrar sistemas")

        self.assertIn("architect:\nDominio:\nArchitecture", result["response"])
        self.assertIn("Pregunta:\nNecesito arquitectura para integrar sistemas", result["response"])
        self.assertEqual(["architect"], result["sources"])

    def test_route_sends_frontend_to_frontend_agent(self):
        result = coordinator.route("Necesito frontend para la pantalla de login")

        self.assertIn("frontend:\nDominio:\nFrontend", result["response"])
        self.assertIn("Pregunta:\nNecesito frontend para la pantalla de login", result["response"])
        self.assertEqual(["frontend"], result["sources"])

    def test_route_sends_backend_to_backend_agent(self):
        result = coordinator.route("Necesito backend para una API de login")

        self.assertIn("backend:\nDominio:\nBackend", result["response"])
        self.assertIn("Pregunta:\nNecesito backend para una API de login", result["response"])
        self.assertEqual(["backend"], result["sources"])

    def test_route_sends_qa_to_qa_agent(self):
        result = coordinator.route("Necesito QA para esta solución")

        self.assertIn("qa:\nDominio:\nQA", result["response"])
        self.assertIn("Pregunta:\nNecesito QA para esta solución", result["response"])
        self.assertEqual(["qa"], result["sources"])

    def test_route_sends_devops_to_devops_agent(self):
        result = coordinator.route("Necesito DevOps para CI/CD y despliegue")

        self.assertIn("devops:\nDominio:\nDevOps", result["response"])
        self.assertIn("Pregunta:\nNecesito DevOps para CI/CD y despliegue", result["response"])
        self.assertEqual(["devops"], result["sources"])

    def test_route_sends_release_management_to_technical_agent(self):
        result = coordinator.route("Necesito Release Management")

        self.assertIn("technical:", result["response"])
        self.assertEqual(["technical"], result["sources"])

    def test_route_sends_architecture_diagram_to_diagram_handler(self):
        result = coordinator.route("Necesito un diagrama de arquitectura")

        self.assertIn("# Diagrama", result["response"])

    def test_director_consolidates_key_agents(self):
        original_architect = director_main.architect
        original_qa = director_main.qa
        original_devops = director_main.devops
        original_technical = director_main.technical
        original_strategist = director_main.strategist

        try:
            director_main.architect = lambda q: {"response": "ARCH", "sources": ["arch"]}
            director_main.qa = lambda q: {"response": "QA", "sources": ["qa"]}
            director_main.devops = lambda q: {"response": "DEVOPS", "sources": ["devops"]}
            director_main.technical = lambda q: {"response": "TECH", "sources": ["tech"]}
            director_main.strategist = lambda q: {"response": "STRAT", "sources": ["strat"]}

            result = director_main.handle("Necesito una revisión completa")

            self.assertIn("# Resumen ejecutivo", result["response"])
            self.assertIn("# Arquitectura", result["response"])
            self.assertIn("# Calidad", result["response"])
            self.assertIn("# Operación", result["response"])
            self.assertIn("# Implementación técnica", result["response"])
            self.assertEqual(["strat", "arch", "qa", "devops", "tech"], result["sources"])
        finally:
            director_main.architect = original_architect
            director_main.qa = original_qa
            director_main.devops = original_devops
            director_main.technical = original_technical
            director_main.strategist = original_strategist


if __name__ == "__main__":
    unittest.main()
