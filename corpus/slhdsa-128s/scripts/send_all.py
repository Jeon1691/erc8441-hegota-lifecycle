
import json,urllib.request,time,sys
RPC="https://rpc.hegota-devnet-0.ethpandaops.io"
def rpc(m,p):
    req=urllib.request.Request(RPC,json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode(),{"content-type":"application/json","user-agent":"curl/8"})
    try:
        return json.load(urllib.request.urlopen(req,timeout=60))
    except urllib.error.HTTPError as e:
        return {"http":e.code,"body":e.read().decode()}
    except Exception as e:
        return {"exc":str(e)}
src,dst=sys.argv[1],sys.argv[2]
out=open(dst,"w")
for l in open(src):
    t=json.loads(l)
    r=rpc("eth_sendRawTransaction",[t["raw"]])
    t2={k:v for k,v in t.items() if k!="raw"}
    t2["resp"]=r
    out.write(json.dumps(t2)+"\n"); out.flush()
    time.sleep(0.4)
print("done")
