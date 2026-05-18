from agents.coordinator.src.main import detect_intent

TESTS = [
    {
        "query": "¿Qué servicios implementa Nexera?",
        "expected_intent": "services",
    },
    {
        "query": "¿Qué herramientas usan en DevOps?",
        "expected_intent": "tools",
    },
    {
        "query": "¿Qué experiencia tiene Nexera?",
        "expected_intent": "experience",
    },
    {
        "query": "¿Cómo estructuro una PMO?",
        "expected_intent": "implementation",
    },
]

print("\nNexera AI - Regression Test\n")

failed = 0

for test in TESTS:
    query = test["query"]
    expected = test["expected_intent"]
    actual = detect_intent(query)

    if actual == expected:
        print(f"✅ OK | {query} | intent={actual}")
    else:
        print(f"❌ FAIL | {query} | expected={expected} | actual={actual}")
        failed += 1

print("\nResultado:")
if failed == 0:
    print("✅ Todas las pruebas pasaron")
else:
    print(f"❌ Fallaron {failed} pruebas")
