# Claude Certified Architect – Foundations (CCAR-F)

Código y materiales de las clases prácticas del curso **[Español] Claude Certified Architect - Foundations (CCAR-F)** de Joan Amengual en Udemy.

## Estructura

Cada carpeta se organiza por sección del curso y, dentro, por práctica:

- `0-Materiales/<Sección>/<carpeta>/`: el código y los archivos de partida de la práctica.
- `1-Enunciados/<Sección>/Enunciado - <Práctica>.html`: los pasos, los prompts y los comandos de cada práctica. Se abre en el navegador y cada prompt o comando tiene un botón **Copiar** que lo copia tal cual, sin cortes de línea.

| Sección | Práctica | Carpeta |
|---|---|---|
| Arquitectura agéntica y orquestación | Un agente de soporte con reglas que no se saltan | `agente-soporte` |
| Diseño de herramientas e integración con MCP | Un servidor MCP que el agente entiende | `servidor-mcp` |
| Configuración y workflows de Claude Code | Configura Claude Code para todo un equipo | `claude-code-equipo` |
| Prompt engineering y salida estructurada | Extrae facturas con salida estructurada | `extraer-facturas` |
| Gestión del contexto y fiabilidad | Un informe multiagente que dice de dónde sale cada dato | `informe-multiagente` |

## Cómo usar este repositorio

1. Clona el repositorio o descárgalo como ZIP desde el botón **Code**.
2. Abre en el terminal la carpeta de la práctica dentro de `0-Materiales` y sigue su enunciado.
3. Sigue la clase en vídeo y usa los archivos como punto de partida.

```bash
git clone https://github.com/joaneeet7/codigo-claude-architect-foundations.git
```

## Requisitos

- [Claude Code](https://code.claude.com) instalado y con sesión iniciada (plan de pago de Claude o cuenta de la Claude Console).
- Python 3.10 o superior (el paquete `mcp` no funciona con versiones anteriores).
- Una clave de la API de Claude para las prácticas que llaman a la API. Las llamadas consumen créditos: unos céntimos por práctica.

## Autor

**Joan Amengual** · [BlockStellart](https://blockstellart.com)
