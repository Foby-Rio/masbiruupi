from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse
import json
import socket
import logic

GRAF, INFO = logic.bangun_graf()

MAP_DATA = {
    "coords": {"v0": [-6.940211, 107.725586], "v1": [-6.939517, 107.725784], "v2": [-6.940037, 107.724141], "v3": [-6.942003, 107.723775], "v4": [-6.942404, 107.721892], "v5": [-6.942979, 107.723055], "v6": [-6.942564, 107.725987], "v7": [-6.939787, 107.721397], "v8": [-6.938798, 107.722708], "v9": [-6.937919, 107.724129], "v10": [-6.937412, 107.722439], "v11": [-6.943111, 107.724215], "v12": [-6.93952, 107.723674], "v13": [-6.940622, 107.726838], "v14": [-6.939071, 107.726252], "v15": [-6.938732, 107.72098], "v16": [-6.937963, 107.721371], "v17": [-6.939249, 107.722197], "v18": [-6.939849, 107.721527], "v19": [-6.937106, 107.722371]},
    "polylines": {"v0|v3": "nzji@sxnpSBSUAIAQAAo@@kA?mE?CAEk@o@GIc@?cADs@BS@s@JKBDj@I@MA?I", "v3|v4": "nzji@sxnpSBSUAIAQA?nAGp@Kv@]zBJBVFhAjA`@^HDLc@FB", "v3|v5": "nzji@sxnpSBSUAIAQAAo@fCFF?A^?B@BBDz@t@f@h@h@h@c@d@IK", "v3|v6": "nzji@sxnpSBSUAIAQAAo@@kA?mE?CAEk@o@GIfAChA?V?h@@?O", "v2|v3": "nzji@sxnpSBSUAIAQAAo@@kA?mE?CAEk@o@GIc@?cADs@BS@s@JKBDj@?JBxB@bBE?S@UBOBKDJ\\", "v11|v3": "nzji@sxnpSBSUAIAQAAo@fCFF?b@@H@FBFD`C~Bd@i@mAmAa@c@FG", "v12|v3": "nzji@sxnpSBSUAIAQAAo@@kA?mE?CAEk@o@GIc@?cADs@BS@s@JKBDj@?JBxB@bB?|@BzAU@e@@m@?m@AUA@M", "v18|v3": "nzji@sxnpSBSUAIAQA?nAGp@Kv@]zB_AOUC?@A@AH?NALG|@?@?@RB@??@QhAWCQAI?K@SBg@BE@G?E?e@DSBE@ON[QLS", "v0|v1": "~jji@ceopS[AAdAlAOFCFAFAH?J@j@@?I", "v1|v9": "~jji@ceopS[A@o@?IWKIAGAKAe@@a@@a@@K?o@CB~EEfAC^CHABE@UAA@ABGp@SCAJ", "v1|v2": "~jji@ceopS[A@o@?IB?n@Bb@F\\Nh@VTJDj@?JBxB@bBE?S@UBOBKDJ\\", "v1|v12": "~jji@ceopS[A@o@?IB?n@Bb@F\\Nh@VTJDj@?JBxB@bB?|@BzAU@e@@m@?m@AUA@M", "v1|v13": "~jji@ceopS[A@o@?IB{B?OBEBAv@?h@@XBR@ZDL@xABKKGGIMKH", "v1|v14": "~jji@ceopS[A@o@?IWKIAGAKA?OI?", "v0|v6": "hoji@}copS?HL@HAEk@JCr@KRAr@CbAEb@?fAChA?V?h@@?O", "v0|v2": "hoji@}copS?HL@HA?JBxB@bBE?S@UBOBKDJ\\", "v0|v13": "hoji@}copS?HL@HAEk@JCr@KRAr@CbAEb@?O}@Gs@CEACECs@DEACCIIYYKKGGIMKH", "v4|v5": "~|ji@ylnpSGCJ[KIKKKKBCxCwCIK", "v4|v7": "~|ji@ylnpSGCMb@EPq@BM^KRCDGBG?UEg@Mi@Kk@GWCQAI?K@SBg@BE@G?E?e@DSBE@ONWOAB", "v15|v4": "~|ji@ylnpSGCMb@EPq@BM^KRCDGBG?UEg@Mi@Kk@GWCQAI?K@SBg@BE@G?E?e@DSBE@ONWh@GAq@QsA]QE[fAYL", "v18|v4": "~|ji@ylnpSGCMb@EPq@BM^KRCDGBG?UEg@Mi@Kk@GWCQAI?K@SBg@BE@G?E?e@DSBE@ON[QLS", "v11|v5": "r`ki@ctnpSHJb@e@l@i@d@i@mAmAa@c@FG", "v11|v6": "~}ji@mfopS?Ni@AW?iA?gABFHj@n@@D?B?lEAjAfCFF?b@@H@FBFD`C~Bd@i@mAmAa@c@FG", "v13|v6": "~}ji@mfopS?Ni@AW?iA?gABO}@Gs@CEACECs@DEACCIIYYKKGGIMKH", "v15|v7": "tlji@winpS@CVNWh@GAq@QsA]QE[fAYL", "v17|v7": "tlji@winpS@COIAA?CB_@?IAO?IEg@CKCIAE?Ew@UICKZ", "v18|v7": "tlji@winpS@CCALS", "v8|v9": "nfji@}qnpSB@ENiASYGs@Ie@Go@S_Aa@KCCCAC@CH]Ha@DK?????ABYd@DJq@z@PND@GF}@SCAJ", "v10|v8": "nfji@}qnpSB@ENLBd@JBA@F@B@B@D@Bn@Rv@T?D@DBHBJDf@?H@N?HC^?B@@f@XWh@GAq@QsA]QEq@UYU]S_ASeBa@CA?CB]AECAcA]FURF", "v12|v8": "nfji@}qnpSB@ENLBd@JBA@F@B@B@D@Bn@Rv@TBABAFAF?F?F@PF\\JLDN@V?AgB?SDi@Bc@@OAg@Ae@?EU@e@@m@?m@AUA@M", "v16|v8": "nfji@}qnpSB@ENLBd@JBA@F@B@B@D@Bn@Rv@T?D@DBHBJDf@?H@N?HC^?B@@f@XWh@GAq@QsA]QEq@UYU]S_ASS`@Qx@", "v17|v8": "nfji@}qnpSB@ENLBd@JBA@F@B@B@D@Bd@NKZ", "v10|v9": "~`ji@yznpS@K[EA???EKACAACAm@A_@@m@?@e@?y@iBBC?AAGW{@HEV?\\CzB?@?B@FAJAHSp@]~AAHn@Lz@^\\LXL^N\\N^LRFFURF", "v12|v9": "~`ji@yznpS@KRBFq@@C@AT@DA@CBIB_@DgAC_Fn@BJ?`@A`@Ad@AJ@F@H@VJB?n@Bb@F\\Nh@VTJDj@?JBxB@bB?|@BzAU@e@@m@?m@AUA@M", "v14|v9": "~`ji@yznpS@KRBFq@@C@AT@DA@CBIB_@DgAC_Fn@BJ?`@A`@Ad@A?OI?", "v19|v9": "~`ji@yznpS@K[EA???EKACAACAm@A_@@m@?@e@?y@iBBC?AAGW{@HEV?\\CzB?@?B@FAJAHSp@]~AAHn@Lz@^\\LXL^N\\NVHCJ", "v10|v16": "x}ii@gpnpSSGGTbA\\B@@DC\\?BB@dB`@S`@Qx@", "v10|v19": "x}ii@gpnpSSGGTSGGCCJ", "v12|v2": "fnji@{znpSK]JENCTCRAD??|@BzAU@e@@m@?m@AUA@M", "v12|v17": "~jji@}wnpSALT@l@@l@?d@ATA?D@d@@f@ANCb@Eh@?R@fBW?OAME]KQGGAG?G?G@C@C@w@UICKZ", "v12|v18": "~jji@}wnpSALT@l@@l@?d@ATA?D@d@@f@ANCb@Eh@?R@fB??C~AAXe@DSBE@ON[QLS", "v13|v14": "zqji@wkopSJIHLFFJJyACMA[ESAYCi@Aw@?C@CD?NCzBWKIAGAKA?OI?", "v15|v16": "`fji@cgnpSXMZgAq@UYU]S_ASS`@Qx@", "v15|v17": "`fji@cgnpSXMZgAPDrA\\p@PF@Vi@g@YAA?CB_@?IAO?IEg@CKCIAE?Ew@UICKZ", "v16|v17": "faji@qinpSPy@Ra@~@R\\RXTp@TPDrA\\p@PF@Vi@g@YAA?CB_@?IAO?IEg@CKCIAE?Ew@UICKZ", "v16|v19": "faji@qinpSPy@Ra@eBa@CA?CB]AECAcA]SGGCCJ", "v17|v18": "hiji@wnnpSJ[HBv@T?D@DBHBJDf@?H@N?HC^?B@@JFLS"},
    "radius": "fnji@wvopSeCHcC\\}Bp@uBbAgBrA{AbBkAnB{@xBg@~BSdC?fCRdCf@~Bz@xBjAnBzA`BfBtAtB`A|Bp@bC\\dCHfCI`C]|Bq@tBaAhBuAzAaBjAoBx@yBf@_CReC?gCSeCg@_Cy@yBkAoB{AcBiBsAuBcA}Bq@aC]gCI",
}


def decode_polyline(s):
    i = lat = lng = 0
    pts = []
    while i < len(s):
        for axis in (0, 1):
            shift = res = 0
            while True:
                b = ord(s[i]) - 63
                i += 1
                res |= (b & 31) << shift
                shift += 5
                if b < 32:
                    break
            delta = ~(res >> 1) if (res & 1) else (res >> 1)
            if axis == 0:
                lat += delta
            else:
                lng += delta
        pts.append([lat / 1e5, lng / 1e5])
    return pts


INIT_DATA = {
    "nodes": [{"id": vid, "nama": nama, "coord": MAP_DATA["coords"][vid]} for vid, nama, _ in logic.DAFTAR_SIMPUL],
    "edges": {k: decode_polyline(v) for k, v in MAP_DATA["polylines"].items()},
    "radius": decode_polyline(MAP_DATA["radius"]),
}


class Handler(SimpleHTTPRequestHandler):
    def send_json(self, data):
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def do_GET(self):
        parsed = urlparse(self.path)

        if parsed.path == "/api/init":
            return self.send_json(INIT_DATA)

        if parsed.path == "/api/dijkstra":
            asal = parse_qs(parsed.query).get("asal", ["v0"])[0]
            return self.send_json({"top5": logic.cari_masjid_alternatif(GRAF, INFO, asal)})

        return super().do_GET()


def get_local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()


if __name__ == "__main__":
    ip = get_local_ip()
    print(f"Laptop : http://127.0.0.1:8000\nHP     : http://{ip}:8000")
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
