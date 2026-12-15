"""Awlawiya student self-check. Run only on your own trusted project."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import textwrap

URL = "https://github.com/almiyead-rgb/awlawiya-ai-software-workshop"
GROUPS = (
    "app/__init__.py app/domain.py app/model_adapter.py app/settings.py app/main.py "
    "model/priority.json requirements.txt requirements-dev.txt tests/test_core.py tests/test_api.py",
    "Dockerfile compose.yaml .dockerignore .env.example scripts/smoke.py tests/test_behavior.py",
    "pyproject.toml REVIEW.md",
)
FILES = set(" ".join(GROUPS).split())
# Trusted course versions only. Never install from the learner's submitted requirements files.
DEPS = (
    "fastapi==0.141.1", "pydantic==2.13.4", "starlette==1.6.0", "httpx2==2.18.0",
    "pytest==8.3.5", "ruff==0.11.13", "mypy==1.16.1", "PyYAML==6.0.3",
)
LOCAL = [
    ("A1", "عقد OpenAPI ومخرجاته", "app/main.py", "راجع مسارات /health و/ready و/v1/predict ونماذج الطلب والاستجابة."),
    ("A2", "طلب صالح 200 وطلبات مرفوضة 422", "app/main.py", "راجع نطاق الحقول، الأنواع الصارمة، الحقول الزائدة والمخرجات."),
    ("A3", "الصحة والجاهزية وتعذّر النموذج 503", "app/main.py / app/settings.py", "راجع MODEL_PATH وحالة غياب أو تلف النموذج؛ لا ترجع تصنيفًا افتراضيًا."),
    ("D1", "Dockerfile: مستخدم غير root وعنوان الصورة", "Dockerfile", "اجعل USER النهائي غير root وأضف عنوان OCI غير فارغ."),
    ("D2", "إعدادات Compose والمنفذ والجاهزية", "compose.yaml / .env.example", "راجع 127.0.0.1:8081 والمنفذ الداخلي 8000 وservice_healthy وAPI_PORT=8081."),
    ("T1", "اختبار الوحدة عند حد الأولوية", "tests/test_core.py / app/domain.py", "أبقِ test_threshold_boundary في قالبك يتوقع high عند 0.5، ولا تعطل الاختبار أو تغيّر توقعه."),
    ("T2", "اختبارات HTTP وحالة الطالب الإضافية", "tests/test_api.py", "أضف طلبًا غير صالح مختلفًا عن حالات البداية وتحقق صراحة من 422."),
    ("T3", "سلوك النموذج في الحالات الثابتة والعطل", "tests/test_behavior.py", "حافظ على اختبارات test_model_behavior وtest_degraded_app وtest_ready_reports_model_version في القالب، بدون تعطيلها."),
    ("Q1", "فحوص Ruff وmypy", "app/ / tests/ / scripts/ / pyproject.toml", "اقرأ الملف والسطر في المخرجات، ثم أصلح الكود أو التنسيق وأعد الفحص."),
]
EXTERNAL = [
    ("D3", "تشغيل Docker فعليًا", "Actions: Run Compose acceptance + Verify the Day 2 port and image label", "قدّم رابط تشغيل يثبت HTTP والمنفذ الحي وعنوان الصورة."),
    ("C1", "خطوة Compile مرتبطة بالكومت", ".github/workflows/workshop.yml / Actions", "أثبت نجاح Compile Python source قبل Install and test على الكومت المطابق."),
    ("C2", "الفشل المقصود ثم الإصلاح", "Actions: تشغيلان على فرع الورشة", "قدّم رابط test_threshold_boundary الفاشل ورابط نجاح الاختبار بعد الإصلاح."),
    ("C3", "وسم الإصدار والنشر", "GitHub Release / Publish the checked image", "طابق كومت الإصدار مع main المتحقق منه وأرفق ناتج النشر."),
    ("C4", "التحقق من نفس بصمة الصورة في Staging", "Actions: Run published image in temporary staging", "قدّم نجاح HTTP على نفس مرجع الصورة الكامل @sha256. اذكر أي حظر إن حدث."),
    ("S1", "المعمارية وفصل المسؤوليات", "ARCHITECTURE.md + app/", "اربط الرسم بملفات الواجهة والقرار وتحميل النموذج والإعدادات."),
    ("S2", "تدفق الطلب والإعدادات والإصدار", "ARCHITECTURE.md + app/settings.py", "اشرح MODEL_PATH وإصدار النموذج وسلوك عدم الجاهزية واربطها بتطبيقك."),
]
assert len(LOCAL) * 5 == 45 and len(EXTERNAL) * 5 == 35


def read_project(raw: bytes):
    if len(raw) > 10 * 1024 * 1024:
        raise ValueError("حجم النوتبوك أكبر من 10 MB. احذف مخرجات الخلايا الكبيرة من نسخة الفحص فقط وأعد تنزيلها.")
    notebook = json.loads(raw.decode("utf-8-sig"))
    if not isinstance(notebook, dict) or not isinstance(notebook.get("cells"), list):
        raise ValueError("الملف ليس نوتبوك .ipynb صالحًا.")
    stage, files, errors = None, {}, []
    seen_stage = False
    for i, cell in enumerate(notebook["cells"], 1):
        if not isinstance(cell, dict) or cell.get("cell_type") != "code":
            continue
        src = cell.get("source", "")
        if isinstance(src, list) and all(isinstance(s, str) for s in src):
            src = "".join(src)
        if not isinstance(src, str):
            errors.append(f"خلية {i}: مصدر الخلية غير صالح.")
            continue
        metadata = cell.get("metadata") or {}
        tags = metadata.get("tags", []) if isinstance(metadata, dict) else []
        tags = {s for s in tags if isinstance(s, str)} if isinstance(tags, list) else set()
        first = src.split("\n", 1)[0].rstrip("\r")
        if first in ("# workshop-state", "# project-file"):
            tags.add(first[2:])
        tags &= {"workshop-state", "project-file"}
        if not tags:
            continue
        location = f"خلية {i}"
        try:
            nodes = ast.parse(src).body
            if len(nodes) != 1 or len(tags) != 1:
                raise ValueError("أبقِ تعليمة واحدة فقط في الخلية المعلّمة كما في القالب.")
            node = nodes[0]
            if "workshop-state" in tags:
                if seen_stage:
                    raise ValueError("خلية STAGE مكررة.")
                seen_stage = True
                if not isinstance(node, ast.Assign) or len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name) or node.targets[0].id != "STAGE":
                    raise ValueError("أبقِ الصيغة STAGE = 3 في خلية التقدم.")
                stage = ast.literal_eval(node.value)
                if type(stage) is not int or stage not in (1, 2, 3):
                    raise ValueError("قيمة STAGE غير صالحة؛ اكتب STAGE = 3 في النسخة النهائية.")
                continue
            call = node.value if isinstance(node, ast.Expr) else None
            if not isinstance(call, ast.Call) or not isinstance(call.func, ast.Name) or call.func.id != "write" or len(call.args) != 2 or call.keywords:
                raise ValueError("حافظ على غلاف الخلية: write('file', 'text').")
            name, body = (ast.literal_eval(arg) for arg in call.args)
            if not isinstance(name, str) or name not in FILES:
                raise ValueError("مسار ملف غير معتمد في قالب أولوية.")
            location += " / " + name
            if name in files:
                raise ValueError("الملف مكرر؛ احتفظ بخلية واحدة له.")
            if not isinstance(body, str) or len(body) > 100_000:
                raise ValueError("محتوى الملف ليس نصًا صالحًا أو أكبر من حد القالب.")
            files[name] = body
        except (ValueError, SyntaxError, TypeError, RecursionError) as exc:
            errors.append(f"{location}: {exc}")
    if stage != 3:
        errors.append(f"STAGE = {stage!r}. اضبط خلية التقدم على STAGE = 3 في النسخة النهائية.")
    absent = sorted(FILES - files.keys())
    if absent:
        errors.append("ملفات مفقودة من الخلايا المعلّمة: " + ", ".join(absent))
    return stage, files, errors


PROBE = r'''
import json
import math
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

NORMAL = {"hours_open": 2, "followups": 0, "service_interrupted": False}
HIGH = {"hours_open": 60, "followups": 7, "service_interrupted": True}
BASE_INVALID = [{}, {**NORMAL, "hours_open": -1}, {**NORMAL, "followups": "0"},
                {**NORMAL, "service_interrupted": 1}, {**NORMAL, "extra": 1}]

def require(ok, msg):
    if not ok:
        raise AssertionError(msg)

class TestAudit:
    def __init__(self):
        self.collected = {}
        self.passed = set()
        self.failed = set()

    def pytest_collection_modifyitems(self, items):
        for item in items:
            base = item.nodeid.split("[", 1)[0]
            self.collected.setdefault(base, []).append(item.nodeid)

    def pytest_runtest_logreport(self, report):
        if report.when == "call" and not getattr(report, "wasxfail", None):
            if report.passed:
                self.passed.add(report.nodeid)
            if report.failed:
                self.failed.add(report.nodeid)

    def problems(self, expected):
        issues = []
        for node, minimum in expected.items():
            items = self.collected.get(node, [])
            if len(items) < minimum:
                issues.append(f"{node}: expected at least {minimum} collected case(s); got {len(items)}.")
            not_passed = [item for item in items if item not in self.passed]
            if not_passed:
                issues.append(f"{node}: did not execute and pass all cases: {', '.join(not_passed)}.")
        return issues


CORE = {"tests/test_core.py::test_threshold_boundary": 1}
BEHAVIOR = {
    "tests/test_behavior.py::test_model_behavior": 1,
    "tests/test_behavior.py::test_degraded_app": 3,
    "tests/test_behavior.py::test_ready_reports_model_version": 1,
}
HTTP = {"tests/test_api.py::test_valid_request": 1, "tests/test_api.py::test_invalid_request": 1}


def check_student_tests(file, expected):
    import pytest
    audit = TestAudit()
    rc = pytest.main(["-q", "--tb=short", file], plugins=[audit])
    issues = audit.problems(expected)
    if issues:
        print("\n".join(issues), flush=True)
    if rc:
        raise SystemExit(rc)
    require(not issues, "Required learner tests are missing, skipped, or incomplete.")
    print("PASS: required learner tests were collected, executed, and passed.")


def controlled_student_check(kind):
    import io
    from contextlib import redirect_stdout, redirect_stderr
    from dataclasses import replace
    import pytest

    changed = []
    if kind == "T1_ASSERT":
        from app import domain
        node = "tests/test_core.py::test_threshold_boundary"
        original = domain.predict

        def changed_boundary(ticket, model):
            prediction = original(ticket, model)
            if model.score(ticket) == 0.5:
                changed.append(True)
                return replace(prediction, priority="normal")
            return prediction
        domain.predict = changed_boundary
    else:
        from fastapi.testclient import TestClient
        node = "tests/test_behavior.py::test_degraded_app"
        original = TestClient.request

        def changed_unavailable(self, method, url, *args, **kwargs):
            response = original(self, method, url, *args, **kwargs)
            if str(url) in {"/ready", "/v1/predict"} and response.status_code == 503:
                changed.append(True)
                response.status_code = 418
            return response
        TestClient.request = changed_unavailable
    audit = TestAudit()
    with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
        rc = pytest.main(["-q", "--tb=short", node], plugins=[audit])
    require(bool(changed) and rc == pytest.ExitCode.TESTS_FAILED and bool(audit.failed),
            f"{node}: the test did not detect a controlled wrong result. Restore its assertions.")
    print(f"PASS: {node} detects a controlled wrong result.")


def pytest_with_capture(mutate=False):
    import pytest
    from fastapi.testclient import TestClient
    orig = TestClient.request
    seen = []
    def canonical(data):
        return json.dumps(data, sort_keys=True, ensure_ascii=False)
    initial = {canonical(item) for item in BASE_INVALID}
    def request(self, method, url, *args, **kwargs):
        response = orig(self, method, url, *args, **kwargs)
        if str(method).upper() == "POST" and str(url) == "/v1/predict" and response.status_code == 422:
            data = kwargs.get("json")
            if isinstance(data, dict) and canonical(data) not in initial:
                seen.append(True)
                if mutate:
                    response.status_code = 418
        return response
    TestClient.request = request
    audit = TestAudit()
    if mutate:
        from contextlib import redirect_stdout, redirect_stderr
        import io
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            rc = pytest.main(["-q", "--tb=short", "tests/test_api.py"], plugins=[audit])
    else:
        rc = pytest.main(["-q", "--tb=short", "tests/test_api.py"], plugins=[audit])
    if mutate:
        require(seen and rc == pytest.ExitCode.TESTS_FAILED and bool(audit.failed),
                "الحالة الإضافية لا تكشف تغيّر الرد من 422؛ أضف assert صريحًا لحالة HTTP 422.")
        print("PASS: the new test detects a wrong status in a controlled rerun")
        return
    if rc:
        raise SystemExit(rc)
    issues = audit.problems(HTTP)
    require(not issues, "\n".join(issues))
    require(seen, "لم تُرصد حالة JSON إضافية تُرجع 422 أثناء اختبارات tests/test_api.py. أضف حالة جديدة وأكد الحالة باختبار صريح.")
    print("PASS: tests/test_api.py and an extra 422 case observed")

def compose():
    import yaml
    data = yaml.safe_load(Path("compose.yaml").read_text())
    services = data["services"]
    api, smoke = services["api"], services["smoke"]
    ports = api.get("ports", [])
    target = {"127.0.0.1:8081:8000", "127.0.0.1:${API_PORT:-8081}:8000"}
    named = any(isinstance(p, dict) and str(p.get("published")) in {"8081","${API_PORT:-8081}"}
                and str(p.get("target")) == "8000" and p.get("host_ip") == "127.0.0.1" for p in ports)
    require(named or any(isinstance(p, str) and p in target for p in ports),
            "compose.yaml → services.api.ports: expected 127.0.0.1:8081 → 8000")
    require(any(line.strip() == "API_PORT=8081" for line in Path(".env.example").read_text().splitlines()),
            ".env.example: expected API_PORT=8081")
    require("--ready-only" in str(api.get("healthcheck", {}).get("test", "")),
            "compose.yaml → services.api.healthcheck.test: expected the readiness smoke command")
    require(smoke.get("depends_on", {}).get("api", {}).get("condition") == "service_healthy",
            "compose.yaml → services.smoke.depends_on.api.condition: expected service_healthy")
    require("http://api:8000" in str(smoke.get("command", "")),
            "compose.yaml → services.smoke.command: preserve http://api:8000")
    require("MODEL_PATH" in api.get("environment", {}) or any(
        line.startswith("MODEL_PATH=") for line in api.get("environment", []) if isinstance(line, str)),
        "compose.yaml → services.api.environment: expected MODEL_PATH")
    print("PASS: Compose configuration (static only, not Docker execution)")

def api_probe(kind):
    from fastapi.testclient import TestClient
    from app.main import create_app
    def send(client, method, path, status, **kw):
        r = client.request(method, path, **kw)
        require(r.status_code == status, f"{method} {path}: expected {status}, got {r.status_code}")
        return r.json()
    def score_ok(body, expected, version):
        return (isinstance(body, dict) and set(body)=={"priority","score","model_version"}
                and body["priority"] == expected and type(body["score"]) in (int,float)
                and math.isfinite(body["score"]) and 0 <= body["score"] <= 1
                and body["model_version"] == version)
    if kind == "A3":
        with TemporaryDirectory() as tmp:
            missing = Path(tmp)/"missing.json"
            corrupt = Path(tmp)/"corrupt.json"
            corrupt.write_text("{broken")
            for path in (missing, corrupt):
                os.environ["MODEL_PATH"] = str(path)
                with TestClient(create_app()) as client:
                    h = send(client,"GET","/health",200)
                    require(h.get("status")=="alive", "/health: expected status=alive")
                    send(client,"GET","/ready",503)
                    send(client,"POST","/v1/predict",503,json=HIGH)
        return
    if kind == "BOUNDARY":
        from app.domain import Ticket, predict
        class Dummy:
            version = "selfcheck"
            def __init__(self, score): self.value = score
            def score(self, ticket): return self.value
        for value, expected in [(0.499,"normal"),(0.5,"high")]:
            got = predict(Ticket(2,0,False), Dummy(value)).priority
            require(got == expected, f"app/domain.py boundary {value}: expected {expected}, got {got}")
        return
    with TestClient(create_app()) as client:
        ready = send(client,"GET","/ready",200)
        version = ready.get("model_version")
        require(ready.get("status")=="ready" and version == "synthetic-lr-v1",
                "/ready: expected ready and model_version synthetic-lr-v1")
        if kind == "A1":
            spec = send(client,"GET","/openapi.json",200)
            route = spec["paths"]["/v1/predict"]["post"]
            req = route["requestBody"]["content"]["application/json"]["schema"]
            res = route["responses"]["200"]["content"]["application/json"]["schema"]
            def schema(s):
                ref=s.get("$ref")
                return spec["components"]["schemas"][ref.rsplit("/",1)[-1]] if ref else s
            req,res = schema(req),schema(res)
            require(set(req.get("required",[])) == set(NORMAL),
                    "OpenAPI request: expected the 3 required fields")
            require(req.get("additionalProperties") is False, "OpenAPI request: extra fields must be forbidden")
            require(set(res.get("required",[])) == {"priority","score","model_version"},
                    "OpenAPI response: expected priority, score, model_version")
            require(all(x in spec["paths"] for x in ("/health","/ready")), "OpenAPI: missing health or ready")
        normal = send(client,"POST","/v1/predict",200,json=NORMAL)
        high = send(client,"POST","/v1/predict",200,json=HIGH)
        require(score_ok(normal,"normal",version), "/v1/predict: normal example does not match response contract")
        require(score_ok(high,"high",version), "/v1/predict: high example does not match response contract")
        require(normal["score"] < high["score"], "/v1/predict: expected normal score below high score")
        if kind == "A2":
            for label, body in [
                ("missing fields", {}), ("hours_open < 0",{**NORMAL,"hours_open":-1}),
                ("hours_open > 720",{**NORMAL,"hours_open":721}),
                ("followups fractional",{**NORMAL,"followups":0.5}),
                ("followups string",{**NORMAL,"followups":"0"}),
                ("followups > 30",{**NORMAL,"followups":31}),
                ("service_interrupted numeric",{**NORMAL,"service_interrupted":1}),
                ("extra field",{**NORMAL,"extra":1}),
            ]:
                r=client.post("/v1/predict",json=body)
                require(r.status_code==422,f"/v1/predict ({label}): expected 422, got {r.status_code}")
            send(client,"POST","/v1/predict",200,json={**NORMAL,"hours_open":2.5})
            send(client,"POST","/v1/predict",200,json={**NORMAL,"hours_open":720,"followups":30})

kind = sys.argv[1]
if kind == "COMPOSE":
    compose()
elif kind == "T1_TESTS":
    check_student_tests("tests/test_core.py", CORE)
elif kind == "T3_TESTS":
    check_student_tests("tests/test_behavior.py", BEHAVIOR)
elif kind in {"T1_ASSERT", "T3_ASSERT"}:
    controlled_student_check(kind)
elif kind in {"API_TESTS", "API_TESTS_ASSERT"}:
    pytest_with_capture(mutate=kind == "API_TESTS_ASSERT")
else:
    api_probe(kind)
    print("PASS:",kind)
'''


def run(args, cwd, timeout=45, install=False):
    keys = ("PATH", "LANG", "LC_ALL", "SSL_CERT_FILE", "SSL_CERT_DIR")
    if install:
        keys += ("HTTPS_PROXY", "HTTP_PROXY", "NO_PROXY", "PIP_INDEX_URL", "PIP_EXTRA_INDEX_URL",
                 "PIP_TRUSTED_HOST", "PIP_CERT", "REQUESTS_CA_BUNDLE")
    env = {k: os.environ[k] for k in keys if k in os.environ}
    env.update(PYTHONIOENCODING="utf-8", PYTEST_DISABLE_PLUGIN_AUTOLOAD="1", HOME=str(cwd),
               PIP_CONFIG_FILE=os.devnull, PYTHONUTF8="1")
    if not install:
        env.update(PIP_NO_INDEX="1")
    def brief(data):
        if isinstance(data, bytes):
            data = data.decode("utf-8", "replace")
        data = re.sub(r"(?i)(https?://)[^/\s@]+@", r"\1[redacted]@", data or "")
        data = data.replace(str(cwd)+os.sep, "")
        data = "".join(c for c in data if c in "\n\t" or c.isprintable())
        if len(data) > 4500:
            data = data[:2100] + "\n…\n" + data[-2100:]
        return data.strip()
    try:
        with tempfile.TemporaryFile(mode="w+b") as log:
            p = subprocess.run([str(arg) for arg in args], cwd=cwd, env=env,
                               stdout=log, stderr=subprocess.STDOUT, timeout=timeout)
            length = log.tell()
            log.seek(0)
            data = log.read(3500)
            if length > 7000:
                log.seek(-3500, os.SEEK_END)
                data += b"\n...\n" + log.read()
            elif length > 3500:
                data += log.read()
        return p.returncode, brief(data)
    except subprocess.TimeoutExpired:
        return None, f"انتهت مهلة الفحص ({timeout}s). جرّب جلسة CPU جديدة؛ إذا تكرر، راجع المدربة."
    except OSError as exc:
        return None, brief(str(exc))


def dockerfile(text):
    lines = re.sub(r"\\\n[ \t]*", " ", text)
    users = re.findall(r"^\s*USER\s+(\S+)", lines, flags=re.M | re.I)
    if not users or users[-1].split(":")[0].lower() in {"root", "0", "00"}:
        return False, "Dockerfile → USER: expected a non-root user in the final image."
    labels = re.findall(r"^\s*LABEL\s+([^\n]+)", lines, flags=re.M | re.I)
    titles = re.findall(r'org\.opencontainers\.image\.title\s*=\s*(?:"([^"]*)"|\x27([^\x27]*)\x27|([^\s"\x27]+))', "\n".join(labels))
    if not titles or not any(p.strip() for p in titles[-1]):
        return False, "Dockerfile → LABEL org.opencontainers.image.title: expected a non-empty title."
    if not re.search(r"^\s*EXPOSE\s+8000(?:/tcp)?\b", lines, re.M | re.I):
        return False, "Dockerfile → EXPOSE: expected the internal port 8000."
    return True, "PASS: Dockerfile content checked; image was not built."


def check(raw: bytes, existing_python: Path | None = None):
    sha = hashlib.sha256(raw).hexdigest()
    try:
        stage, files, problems = read_project(raw)
    except (ValueError, UnicodeError, RecursionError) as exc:
        return sha, None, [f"تعذّرت قراءة الملف: {exc}"], {}
    results = {}
    fatal = any(not e.startswith("STAGE = ") for e in problems)
    if fatal:
        return sha, stage, problems, results
    results["D1"] = dockerfile(files["Dockerfile"])
    with tempfile.TemporaryDirectory(prefix="awlawiya_check_") as work:
        root = Path(work).resolve()
        project = root / "project"
        project.mkdir()
        for name, body in files.items():
            dest = project / name
            dest.parent.mkdir(exist_ok=True, parents=True)
            dest.write_text(body, encoding="utf-8")
        (project / "_awlawiya_probe.py").write_text(PROBE, encoding="utf-8")
        py = existing_python
        if py is None:
            venv = root / "venv"
            print("تجهيز بيئة فحص مؤقتة. قد يستغرق تنزيل الأدوات دقيقة أو أكثر.", flush=True)
            code, log = run([sys.executable, "-m", "venv", str(venv)], root, 55, install=True)
            py = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
            if code == 0:
                code, log = run([py, "-m", "pip", "install", "--disable-pip-version-check", "--no-input",
                                 "--only-binary=:all:", "--timeout", "12", "--retries", "1", *DEPS],
                                root, 150, install=True)
            if code != 0:
                reason = "تعذّر تجهيز البيئة؛ لا تُحتسب الفحوص المتأثرة كأخطاء في المشروع."
                problems.append(reason)
                for key, *_ in LOCAL:
                    if key != "D1":
                        results[key] = (None, reason)
                problems.append(log)
                return sha, stage, problems, results

        def execute(key, plans):
            print(f"فحص {key}…", flush=True)
            combined = []
            status = True
            for args in plans:
                code, detail = run([py, *args], project, 50)
                combined.append(detail)
                if code is not None and code != 0:
                    status = False
                elif code is None and status is True:
                    status = None
            results[key] = (status, "\n".join(x for x in combined if x))

        probe = lambda k: ["_awlawiya_probe.py", k]
        for key in ("A1", "A2", "A3"):
            execute(key, [probe(key)])
        execute("D2", [probe("COMPOSE")])
        execute("T1", [probe("T1_TESTS"), probe("BOUNDARY"), probe("T1_ASSERT")])
        execute("T2", [probe("API_TESTS"), probe("API_TESTS_ASSERT")])
        execute("T3", [probe("T3_TESTS"), probe("T3_ASSERT")])
        execute("Q1", [
            ["-m","ruff","check","app","tests","scripts"],
            ["-m","ruff","format","--check","app","tests","scripts"],
            ["-m","mypy","app"],
        ])
    return sha, stage, problems, results


def report(raw: bytes, filename: str, existing_python: Path | None = None):
    sha, stage, problems, results = check(raw, existing_python)
    passed = 5 * sum(state is True for state, _ in results.values())
    failed = 5 * sum(state is False for state, _ in results.values())
    no_run = 45 - passed - failed
    lines = [
        "أولوية | تقرير الفحص الذاتي للمتطلبات التقنية | الإصدار 2",
        "ليس تقييم المشروع من 100 ولا يغطي 20 نقطة إدارية. الأوزان من سلم الورشة المقترح، لا من اعتماد رسمي.",
        f"الملف المفحوص: {Path(filename).name} | STAGE = {stage}",
        f"بصمة الملف (SHA-256؛ ليست معرّف Git): {sha}",
        f"النقاط التقنية المحلية المثبتة: {passed} من 45 ممكنة محليًا.",
        f"من أصل 45 محلية: {passed} نجحت، {failed} تحتاج تصحيحًا، {no_run} لم تُتحقق.",
        "35 نقطة تقنية أخرى تتطلب أدلة خارج كولاب أو مراجعة المدربة. ليست صفرًا ولا نجاحًا.",
        "تنبيه: نجاح الإعدادات المكتوبة لا يثبت تشغيل Docker أو النشر. لا يتحقق هذا الفحص من النسخة الموجودة في GitHub.",
    ]
    if problems:
        lines += ["", "ملاحظات التهيئة أو الملف:"] + ["- " + p for p in problems if p]
    lines += ["", "الفحوص المحلية (5 نقاط لكل بند؛ النجاح للبند بعد اجتيازه):"]
    for key, name, location, advice in LOCAL:
        ok, detail = results.get(key, (None, "لم يبدأ هذا الفحص؛ راجع ملاحظات التهيئة أو الملف."))
        word = "نجح" if ok is True else "يحتاج تصحيحًا" if ok is False else "غير متحقق"
        lines.append(f"\n[{key}] {name}: {word} | {'5/5' if ok is True else '0/5' if ok is False else 'معلّق'}")
        lines.append("أين؟ " + location)
        if detail:
            lines.append(detail)
        if ok is False:
            lines.append("الخطوة التالية: " + advice)
        elif ok is None:
            lines.append("الخطوة التالية: عالج سبب عدم التشغيل ثم أعد الفحص.")
    lines += ["", "بنود الأدلة الخارجية (35 نقطة تقنية غير محسوبة هنا):"]
    for key,name,location,advice in EXTERNAL:
        lines += [f"[{key}] {name} | معلّق (5 نقاط) | {location}", "  " + advice]
    lines += ["", "احتفظ بالتقرير لنفسك قبل التسليم. أرسل أدلة GitHub الفعلية بالطريقة التي تحددها المدربة.",
              "سلم الأدلة: " + URL + "/blob/main/RUBRIC.md"]
    return "\n".join(lines)+"\n", results


def colab_self_check():
    from google.colab import files
    old = Path.cwd()
    with tempfile.TemporaryDirectory(prefix="awlawiya_upload_") as tmp:
        try:
            os.chdir(tmp)
            print("ارفع نسخة نوتبوك أولوية النهائية التي نزّلتها من Colab أو من كومت التسليم في GitHub.")
            uploaded = files.upload()
        finally:
            os.chdir(old)
    if len(uploaded) != 1 or not next(iter(uploaded), "").lower().endswith(".ipynb"):
        print("اختر ملفًا واحدًا بامتداد .ipynb فقط، ثم أعد تشغيل خلية الفحص.")
        return
    name, raw = next(iter(uploaded.items()))
    try:
        body, _ = report(raw, name)
    except Exception as exc:
        print(f"تعذّر إكمال الفحص ({type(exc).__name__}). لم تُعطَ درجة؛ تواصل مع المدربة إذا تكرر.")
        return
    print("\n" + body)
    out = Path(tempfile.mkdtemp(prefix="awlawiya_report_")) / "Awlawiya_Technical_Report.txt"
    out.write_text(body, encoding="utf-8-sig")
    print("مسار التقرير داخل جلسة كولاب:", out)
    try:
        files.download(str(out))
    except Exception:
        print("تعذّر بدء التنزيل من المتصفح. التقرير معروض أعلاه، ويمكن حفظه من ملفات كولاب.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebook", type=Path)
    parser.add_argument("--out", type=Path, default=Path("Awlawiya_Technical_Report.txt"))
    args = parser.parse_args()
    if not args.notebook.is_file() or args.notebook.suffix.lower() != ".ipynb":
        parser.error("اختر ملف نوتبوك موجودًا بامتداد .ipynb.")
    if args.out.resolve() == args.notebook.resolve():
        parser.error("مسار التقرير يجب أن يختلف عن ملف المشروع.")
    body, _ = report(args.notebook.read_bytes(), args.notebook.name)
    print(body)
    try:
        with args.out.open("x", encoding="utf-8-sig") as output:
            output.write(body)
    except FileExistsError:
        print("لم يُستبدل التقرير القديم. استخدم --out لتحديد اسم جديد.", file=sys.stderr)



if __name__ == "__main__":
    main()
