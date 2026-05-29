from typing import Dict, List


def analyze_incident(data: Dict) -> Dict:
    status = (data.get("status") or "").lower()
    logs = (data.get("logs") or "").lower()
    events = (data.get("events") or "").lower()
    describe = (data.get("describe_output") or "").lower()
    pod = data.get("pod_name", "<pod>")
    ns = data.get("namespace", "default")

    evidence: List[str] = []
    commands = [
        f"kubectl get pod {pod} -n {ns}",
        f"kubectl describe pod {pod} -n {ns}",
        f"kubectl logs {pod} -n {ns} --previous",
        f"kubectl get events -n {ns} --sort-by=.lastTimestamp",
    ]

    if "crashloopbackoff" in status:
        evidence.append("Pod status indicates repeated container restarts.")
        if "modulenotfounderror" in logs or "no module named" in logs:
            return _result(
                "Application dependency or import path failure inside the container.",
                "high", evidence + ["Logs contain Python module import failure."], commands,
                [
                    "Check Dockerfile COPY paths and working directory.",
                    "Confirm requirements.txt contains the missing dependency.",
                    "Rebuild and push the image with the correct dependency set.",
                    "Restart deployment after image fix."
                ]
            )
        return _result(
            "Application process is exiting repeatedly.", "high", evidence, commands,
            ["Inspect previous logs.", "Check container command/args.", "Validate config maps and secrets.", "Check health probe settings."]
        )

    if "imagepullbackoff" in status or "errimagepull" in status:
        evidence.append("Kubernetes cannot pull the container image.")
        return _result(
            "Invalid image name, missing tag, private registry auth issue, or image does not exist.",
            "high", evidence, commands + [f"kubectl get secret -n {ns}"],
            ["Verify image repository and tag.", "Check imagePullSecrets.", "Confirm registry credentials.", "Try docker pull locally."]
        )

    if "oomkilled" in status or "oomkilled" in describe or "out of memory" in events:
        evidence.append("Container was killed because memory usage exceeded limit.")
        return _result(
            "Memory limit is too low or application has memory leak/spike.",
            "critical", evidence, commands + [f"kubectl top pod {pod} -n {ns}"],
            ["Increase memory limit temporarily.", "Check memory metrics.", "Analyze recent traffic or batch jobs.", "Profile application memory usage."]
        )

    if "pending" in status:
        evidence.append("Pod is not scheduled onto a node.")
        return _result(
            "Insufficient cluster resources, node selector mismatch, taints, or PVC binding issue.",
            "medium", evidence, commands + ["kubectl get nodes", "kubectl describe nodes"],
            ["Check node capacity.", "Review nodeSelector and tolerations.", "Check PVC status.", "Scale nodes if required."]
        )

    if "service" in logs and "selector" in logs:
        evidence.append("Input mentions service selector problem.")
        return _result(
            "Service selector does not match pod labels.",
            "medium", evidence, commands + [f"kubectl get svc -n {ns} -o wide", f"kubectl get pods -n {ns} --show-labels"],
            ["Compare Service selector with Pod labels.", "Patch the Service selector or Deployment labels.", "Test using port-forward or curl from inside cluster."]
        )

    return _result(
        "Unknown issue. More logs, events, and describe output are needed.",
        "unknown", evidence or ["No matching rule found."], commands,
        ["Collect describe output.", "Collect previous logs.", "Check recent deployment changes.", "Check cluster events."]
    )


def _result(root_cause, severity, evidence, commands, fix_steps):
    return {
        "probable_root_cause": root_cause,
        "severity": severity,
        "evidence": evidence,
        "recommended_commands": commands,
        "fix_steps": fix_steps,
    }
