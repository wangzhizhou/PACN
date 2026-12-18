import json, sys
MODE=sys.argv[1] if len(sys.argv)>1 else "pass"
PROFILE={"id":"pacn:harness-self-test-v1","version":"1.0"}
VERSIONS={"Conformance Harness":"0.1.4"}
for line in sys.stdin:
    req=json.loads(line); op=req["operation"]; args=req.get("arguments",{})
    if op=="describe": result={"implementation_id":"pacn:fake-adapter","build":"test","profile":PROFILE,"contract_versions":VERSIONS}
    elif op=="reset": result={"reset":True}
    elif op=="run_vector":
        f=args["fixture"]; result={"fixture_id":f["fixture_id"],"status":MODE,"executed":True,"actual":f["expected"]["actual"],"state_changes":f["expected"].get("state_changes",[])}
    elif op=="shutdown": result={"stopped":True}
    else:
        print(json.dumps({"request_id":req["request_id"],"error":{"code":"unsupported_operation"}}),flush=True); continue
    print(json.dumps({"request_id":req["request_id"],"result":result}),flush=True)
