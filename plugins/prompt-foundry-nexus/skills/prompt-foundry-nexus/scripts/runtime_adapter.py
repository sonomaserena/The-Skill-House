#!/usr/bin/env python3
"""Offline text-only request exporter and provider-response importer. Never makes network calls."""
import argparse
import json
import re
import sys
from pathlib import Path
from evaluate import strict_json, nonblank, require, sha

PROVIDERS = ("openai-api", "anthropic-api", "gemini-api")
MANUAL = ("generic", "chatgpt", "claude", "claude-code", "codex", "gemini")

def prepare(profile, model, instructions, task_input, max_output_tokens):
    require(profile in PROVIDERS + MANUAL, "unknown runtime profile")
    require(nonblank(instructions) and nonblank(task_input), "instructions and task input required")
    if profile in MANUAL:
        return {"profile":profile,"method":"manual_handoff","model":model or "Unknown / Not provided","instructions":instructions,"task_input":task_input,"tool_inventory":[],"capabilities":"unknown","network_called":False}
    require(isinstance(model,str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}",model), "explicit provider model ID required")
    require(type(max_output_tokens) is int and 1 <= max_output_tokens <= 32768, "explicit output token cap 1..32768 required (adapter limit, not model entitlement)")
    if profile == "openai-api":
        endpoint="https://api.openai.com/v1/responses"
        body={"model":model,"instructions":instructions,"input":task_input,"max_output_tokens":max_output_tokens,"store":False}
    elif profile == "anthropic-api":
        endpoint="https://api.anthropic.com/v1/messages"
        body={"model":model,"system":instructions,"messages":[{"role":"user","content":task_input}],"max_tokens":max_output_tokens}
    else:
        require(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}",model), "invalid Gemini model ID")
        endpoint=f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        body={"systemInstruction":{"parts":[{"text":instructions}]},"contents":[{"role":"user","parts":[{"text":task_input}]}],"generationConfig":{"maxOutputTokens":max_output_tokens,"candidateCount":1}}
    return {"profile":profile,"method":"request_export","endpoint":endpoint,"model":model,"body":body,"tool_inventory":[],"network_called":False,"note":"No credentials or authorization included; separately authorize any live submission. Provider availability, limits and retention not verified by export."}

def visible_text(profile, response):
    require(profile in PROVIDERS, "API profile required for response import")
    require(type(response) is dict and not response.get("error"), "provider error or invalid response")
    parts=[]
    if profile=="openai-api":
        require(response.get("status")=="completed", "response not completed")
        for item in response.get("output",[]):
            if item.get("type")=="reasoning":
                continue
            require(item.get("type")=="message" and item.get("role")=="assistant" and item.get("status")=="completed", "nontext/tool/incomplete output")
            for p in item.get("content",[]):
                require(p.get("type")=="output_text" and isinstance(p.get("text"),str), "refusal or nontext output")
                parts.append(p["text"])
        model=response.get("model")
        usage=response.get("usage")
    elif profile=="anthropic-api":
        require(response.get("stop_reason") in ("end_turn","stop_sequence"), "response stopped incompletely or requested tools")
        for p in response.get("content",[]):
            if p.get("type") in ("thinking","redacted_thinking"):
                continue
            require(p.get("type")=="text" and isinstance(p.get("text"),str), "nontext/tool output")
            parts.append(p["text"])
        model=response.get("model")
        usage=response.get("usage")
    else:
        require(not response.get("promptFeedback",{}).get("blockReason"), "prompt blocked")
        candidates=response.get("candidates",[])
        require(len(candidates)==1 and candidates[0].get("finishReason")=="STOP", "missing, ambiguous or incomplete candidate")
        for p in candidates[0].get("content",{}).get("parts",[]):
            if p.get("thought") is True:
                continue
            require(isinstance(p.get("text"),str) and not any(k in p for k in ("functionCall","functionResponse","inlineData","executableCode","codeExecutionResult","fileData")), "nontext/tool output")
            parts.append(p["text"])
        model=response.get("modelVersion")
        usage=response.get("usageMetadata")
    output="".join(parts)
    require(nonblank(output), "no visible text output")
    return {"profile":profile,"reported_model":model if nonblank(model) else "Unknown / Not provided","visible_text":output,"output_sha256":sha(output.encode("utf-8")),"reported_usage":usage if isinstance(usage,dict) else None,"network_called":False,"evidence_limit":"Imported response; provenance and independent execution not authenticated by this adapter."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="command",required=True)
    b=sub.add_parser("prepare"); b.add_argument("--profile",required=True,choices=PROVIDERS+MANUAL); b.add_argument("--model"); b.add_argument("--instructions",required=True,type=Path); b.add_argument("--input",required=True,type=Path); b.add_argument("--max-output-tokens",type=int)
    n=sub.add_parser("normalize"); n.add_argument("--profile",required=True,choices=PROVIDERS); n.add_argument("--response",required=True,type=Path)
    a=p.parse_args()
    try:
        if a.command=="prepare":
            result=prepare(a.profile,a.model,a.instructions.read_bytes().decode("utf-8"),a.input.read_bytes().decode("utf-8"),a.max_output_tokens)
        else:
            raw=a.response.read_bytes();result=visible_text(a.profile,strict_json(raw));result["response_sha256"]=sha(raw)
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 0
    except Exception as exc:
        print(json.dumps({"error":str(exc),"network_called":False}),file=sys.stderr);return 1

if __name__=="__main__":
    sys.exit(main())
