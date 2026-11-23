import ollama
import subprocess
import json
from pathlib import Path

MODEL = "qwen3.5:9b"
SANDBOX = Path("./sandbox").resolve()
SANDBOX.mkdir(exist_ok=True)

# ---------- ИНСТРУМЕНТЫ ----------

def _safe_path(path: str) -> Path:
    """Не даём выйти за пределы песочницы."""
    p = (SANDBOX / path).resolve()
    if not str(p).startswith(str(SANDBOX)):
        raise ValueError(f"Путь вне песочницы: {path}")
    return p

def write_file(path: str, content: str) -> str:
    """Создать или перезаписать файл в песочнице."""
    p = _safe_path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
    return f"OK: записан {path} ({len(content)} байт)"

def read_file(path: str) -> str:
    """Прочитать файл из песочницы."""
    p = _safe_path(path)
    if not p.exists():
        return f"ОШИБКА: файла {path} нет"
    return p.read_text(encoding="utf-8")

def list_files() -> str:
    """Список файлов в песочнице (рекурсивно)."""
    files = [str(p.relative_to(SANDBOX)) for p in SANDBOX.rglob("*") if p.is_file()]
    return "\n".join(files) if files else "(пусто)"

def run_python(path: str) -> str:
    """Запустить python-файл из песочницы, вернуть stdout+stderr."""
    p = _safe_path(path)
    if not p.exists():
        return f"ОШИБКА: файла {path} нет"
    try:
        r = subprocess.run(
            ["python", str(p)],
            cwd=SANDBOX,
            capture_output=True, text=True, timeout=20,
        )
        out = r.stdout.strip()
        err = r.stderr.strip()
        return f"exit={r.returncode}\nstdout:\n{out}\nstderr:\n{err}"
    except subprocess.TimeoutExpired:
        return "ОШИБКА: таймаут 20 сек"

# ---------- ОПИСАНИЕ ИНСТРУМЕНТОВ ДЛЯ МОДЕЛИ ----------

TOOLS = [
    {"type": "function", "function": {
        "name": "write_file",
        "description": "Создать или перезаписать файл в песочнице",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string", "description": "Путь относительно песочницы, напр. main.py"},
            "content": {"type": "string", "description": "Полное содержимое файла"},
        }, "required": ["path", "content"]}}},
    {"type": "function", "function": {
        "name": "read_file",
        "description": "Прочитать файл из песочницы",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string"},
        }, "required": ["path"]}}},
    {"type": "function", "function": {
        "name": "list_files",
        "description": "Показать все файлы в песочнице",
        "parameters": {"type": "object", "properties": {}}}},
    {"type": "function", "function": {
        "name": "run_python",
        "description": "Запустить python-файл и получить stdout/stderr/код возврата",
        "parameters": {"type": "object", "properties": {
            "path": {"type": "string"},
        }, "required": ["path"]}}},
]

TOOL_IMPL = {
    "write_file": write_file,
    "read_file": read_file,
    "list_files": list_files,
    "run_python": run_python,
}

# ---------- ЦИКЛ АГЕНТА ----------

SYSTEM = """Ты — автономный агент-программист. Твоя задача — по запросу пользователя
спланировать и создать простую программу из нескольких Python-файлов в песочнице.

Правила:
1. Сначала подумай, какие файлы нужны и за что каждый отвечает.
2. Создавай файлы по одному через write_file.
3. После создания запусти главный файл через run_python и проверь вывод.
4. Если есть ошибка — прочитай её, исправь файл и запусти снова.
5. Когда программа работает корректно — дай краткий итоговый ответ пользователю.

Не пиши весь код в одном ответе — используй инструменты."""

def run_agent(user_task: str, max_steps: int = 25) -> None:
    messages = [
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": user_task},
    ]
    for step in range(1, max_steps + 1):
        resp = ollama.chat(model=MODEL, messages=messages, tools=TOOLS)
        msg = resp["message"]
        messages.append(msg)

        if msg.get("tool_calls"):
            for call in msg["tool_calls"]:
                name = call["function"]["name"]
                args = call["function"]["arguments"] or {}
                print(f"\n[шаг {step}] {name}({json.dumps(args, ensure_ascii=False)[:120]}...)")
                try:
                    result = TOOL_IMPL[name](**args)
                except Exception as e:
                    result = f"ОШИБКА инструмента: {e}"
                print(f"  → {result[:300]}")
                messages.append({
                    "role": "tool",
                    "tool_name": name,
                    "content": str(result),
                })
        else:
            print(f"\n=== ФИНАЛ (шаг {step}) ===\n{msg.get('content','')}")
            return

    print(f"\n!!! Достигнут лимит шагов ({max_steps}). Последний ответ модели:")
    print(messages[-1].get("content", ""))

if __name__ == "__main__":
    task = input("Задача: ").strip() or (
        "Создай простую программу из 3 файлов: utils.py (функция add), "
        "app.py (использует utils.add для сложения двух чисел), "
        "и test_app.py (проверяет, что add работает). Запусти app.py и test_app.py."
    )
    run_agent(task)