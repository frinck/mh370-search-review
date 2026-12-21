"""Offline audit of the public data extracts. See PILOT.md for page references."""
from collections import Counter
from decimal import Decimal
from statistics import mean

from measurements import check, epoch, read


def check_log(frames, selection):
    check(len(frames) == 94 and len(selection) == 13, "Unexpected register size")
    check(len({(r["utc"],r["ior_channel"],r["su_hex"]) for r in frames}) == len(frames),
          "Duplicate reception")
    times = [epoch(r["utc"]) for r in frames]
    check(times == sorted(times), "Messages out of order")
    expected_codes = ["10","15","22","62","30","15","15","15","15","30","15","10","15"]
    expected_sigma = ["","43","29","29","","29","29","29","29","","29","63","43"]
    expected_bto = ["unlisted","anomaly","standard","standard","absent","standard",
                    "standard","standard","standard","absent","standard","channel","anomaly"]
    for i, row in enumerate(selection):
        check(row["id"] == f"S{i+1:02}", "Unexpected reception order")
        found = [x for x in frames if x["utc"] == row["utc"] and x["su_hex"] == "0x"+expected_codes[i]]
        check(len(found) == 1, f"Missing or ambiguous {row['id']}")
        x = found[0]
        check((x["bto_us"], x["bfo_hz"], x["pdf_page"]) ==
              (row["raw_bto_us"],row["raw_bfo_hz"],row["log_page"]), f"Mismatch {row['id']}")
        check(("C" if x["family"]=="C" else x["ior_channel"].split("-")[0])==row["channel"],
              "Wrong channel")
        use = "unlisted" if i == 0 else "no" if i in (1,11,12) else "yes"
        check((row["dst_t10_1_bto"], row["dst_t10_1_sigma_us"], row["dst_t10_1_bfo"]) ==
              (expected_bto[i], expected_sigma[i], use), "Check DST Table 10.1")
    check(all((r["family"]=="C") == (r["bto_us"]=="") for r in frames), "Blank timing rule")
    calls = []
    for hour, expected in [("18", (51,86,90,88)), ("23", (29,216,222,217))]:
        hz = [int(x["bfo_hz"]) for x in frames if x["family"]=="C" and x["utc"][11:13]==hour]
        check((len(hz),min(hz),max(hz),round(mean(hz)))==expected,
              "Call does not match Ashton Table 6")
        calls.append(dict(n=len(hz), min_hz=min(hz), max_hz=max(hz), mean_hz=mean(hz)))
    return dict(rows=len(frames), matched=len(selection), calls=calls,
                shared_times=len(times)-len(set(times)))


def check_ga(rows):
    """Fixed source checks, separate from arithmetic and coverage interpretation."""
    counts = Counter((r["page"], r["table"]) for r in rows)
    check(counts == {("6","1"):3, ("6","2"):11, ("8","3"):6}, "GA table size or page")
    data = {r["key"]:r for r in rows}
    check(len(data) == 20, "GA duplicate")
    for key, name, product, res, n in [
        ("SAS","Go Phoenix","synthetic_aperture","0.10","81100"),
        ("MBES","Go Phoenix","multibeam_backscatter","1","130"),
        ("SSS","Fugro Equator","side_scan","1","85")]:
        r = data[key]
        check((r["table"],r["source_or_group"],r["category"],r["table_resolution_m"],
               r["file_count"])==("1",name,product,res,n), "Table 1 product mismatch")
    lines = []
    for i, code in enumerate("8N 2S 14S 5S 24 28S 24 2S 24N 8N 19N".split(),1):
        r = data[f"GA_{i:02}"]
        origin = "possibly_human_made" if i in (3,4,11) else "likely_geological"
        check((r["table"],r["source_or_group"],r["category"])==("2","Z2L"+code,origin),
              "Table 2 mapping mismatch")
        lines.append(r["source_or_group"])
    values = {}
    for key, val in zip(["additional","equipment","lpd","track","terrain","shadow"],
                        ["1.57","5.37","48.91","0.17","8.44","8.33"]):
        r = data[key]
        kind = "lower_detection" if key=="lpd" else "gap"
        check((r["table"],r["area_km2"],r["source_or_group"])==("3",val,kind),
              "Table 3 area or type mismatch")
        values[key] = Decimal(r["area_km2"])
    total = sum(values.values())
    check(total==Decimal("72.79") and total-values["additional"]==Decimal("71.22"),
          "Table 3 totals disagree")
    return dict(files=sum(int(r["file_count"]) for r in rows if r["table"]=="1"),
                rows=len(rows), contacts=len(lines), lines=len(set(lines)),
                gap_km2=str(total-values["lpd"]), lower_detection_km2=str(values["lpd"]),
                total_km2=str(total), later_coverage="unverified",
                resolution_note="SSS text 10 cm vs Table 1 1 m, product correspondence unknown")


if __name__ == "__main__":
    print(check_log(read("receptions.csv"),read("satcom-review.csv")))
    print(check_ga(read("ga-review.csv")))
