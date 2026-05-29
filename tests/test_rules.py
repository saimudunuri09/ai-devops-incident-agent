from app.agent.rules import analyze_incident


def test_crashloop_modulenotfound():
    result = analyze_incident({
        "pod_name": "api",
        "namespace": "default",
        "status": "CrashLoopBackOff",
        "logs": "ModuleNotFoundError: No module named app",
    })
    assert "dependency" in result["probable_root_cause"].lower() or "import" in result["probable_root_cause"].lower()
    assert result["severity"] == "high"
