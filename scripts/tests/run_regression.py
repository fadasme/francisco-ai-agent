from agents.coordinator.src.main import (
    detect_intent,
    route
)

TESTS = [

    {
        "query":"¿Qué servicios implementa Nexera?",
        "intent":"services",
        "contains":[
            "PMO",
            "QA",
            "DevOps"
        ]
    },

    {
        "query":"¿Qué herramientas usan en DevOps?",
        "intent":"tools",
        "contains":[
            "Jenkins",
            "Sonarqube",
            "Azure DevOps"
        ]
    },

    {
        "query":"¿Qué experiencia tiene Nexera?",
        "intent":"experience",
        "contains":[
            "Banco Pichincha",
            "OnnetFibra",
            "Workmate"
        ]
    },

    {
        "query":"¿Cómo estructuro una PMO?",
        "intent":"implementation",
        "contains":[
            "Levantamiento",
            "KPIs",
            "Roadmap"
        ]
    },

    {
        "query":"Necesito arquitectura para integrar CRM, ERP y portal web",
        "intent":"architecture",
        "contains":[
            "Arquitectura",
            "Componentes",
            "Integraciones"
        ]
    },

    {
        "query":"Necesito QA para una funcionalidad de login",
        "intent":"qa",
        "contains":[
            "QA",
            "Casos de prueba",
            "Criterios de aceptación"
        ]
    },

    {
        "query":"Necesito DevOps para CI/CD y despliegue a producción",
        "intent":"devops",
        "contains":[
            "DevOps",
            "Flujo recomendado",
            "Riesgos"
        ]
    },

    {
        "query":"Necesito una revisión completa de la solución",
        "intent":"implementation",
        "contains":[
            "Arquitectura",
            "Calidad",
            "Operación",
            "Implementación técnica"
        ]
    },

    {
        "query":"Necesito frontend para la pantalla de login",
        "intent":"frontend",
        "contains":[
            "Frontend",
            "Interfaz",
            "Componentes"
        ]
    },

    {
        "query":"Necesito backend para una API de login",
        "intent":"backend",
        "contains":[
            "Backend",
            "Endpoints",
            "Modelos"
        ]
    }

]


print(
    "\nNexera AI Regression Suite\n"
)

failed=0

global_score=0

global_total=0


for test in TESTS:

    q=test["query"]

    expected_intent=test["intent"]

    detected=detect_intent(q)

    result=route(q)

    response=result[
        "response"
    ]


    print(
        "\n--------------------------------"
    )

    print(
        q
    )


    if detected==expected_intent:

        print(
            f"Intent: OK ({detected})"
        )

    else:

        failed+=1

        print(
            f"Intent FAIL expected={expected_intent} actual={detected}"
        )


    local_score=0


    for item in test["contains"]:

        global_total+=1

        if item.lower() in response.lower():

            local_score+=1

            global_score+=1

            print(
                "✓",
                item
            )

        else:

            print(
                "✗",
                item
            )


    print(
        f"Score: {local_score}/{len(test['contains'])}"
    )

    print(
        "Response preview:",
        response[:240].replace("\n", " ")
    )


print(
    "\n=========================="
)

print(
    f"Global Score: {global_score}/{global_total}"
)


if failed==0:

    print(
        "\n✅ Intent tests OK"
    )

else:

    print(
        "\n❌ Intent failures"
    )
