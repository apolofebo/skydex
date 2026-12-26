from rv_fetch import *
import struct


def readfooter(url):
    response = requests.get(
        url, headers={"Range": "bytes=-65536"}, timeout=20, stream=True
    )
    if response.status_code != 206:
        print(
            "bad footer",
            response.status_code,
            url,
            response.headers.get("Content-Length"),
            flush=True,
        )
        response.close()
        return
    content = response.content
    n = int(response.headers["Content-Range"].split("/")[-1])
    m = struct.unpack("<I", content[-8:-4])[0] + 8
    if m > len(content):
        content = req(url, n - m, n - 1).content
    assert content[-4:] == b"PAR1"
    meta = pq.read_metadata(io.BytesIO(b"PAR1" + content[-m:]))
    print(
        "metadata",
        url.split("/")[-1],
        n,
        m,
        meta.num_rows,
        meta.num_row_groups,
        flush=True,
    )
    return meta


def download(sid, name):
    for url in key(sid, name):
        meta = readfooter(url)
        if not meta:
            continue
        cols = meta.schema.names
        i = cols.index("source_id")
        for j in range(meta.num_row_groups):
            grp = meta.row_group(j)
            x = grp.column(i).statistics
            if j in (0, meta.num_row_groups - 1):
                print("group", j, x.min, x.max, flush=True)
            if x.min <= sid <= x.max:
                import tempfile

                with tempfile.TemporaryFile(dir=".") as f:
                    f.write(b"PAR1")
                    cols = []
                    for lo, hi in [(1, 1), (3, 13), (16, 16), (20, 24)]:
                        a, b = grp.column(lo), grp.column(hi)
                        begin = a.dictionary_page_offset or a.data_page_offset
                        end = (
                            b.dictionary_page_offset or b.data_page_offset
                        ) + b.total_compressed_size
                        print("reading group", j, begin, end, flush=True)
                        for trial in range(3):
                            try:
                                content = req(url, begin, end - 1).content
                                assert len(content) == end - begin, (
                                    len(content),
                                    end - begin,
                                )
                                break
                            except Exception as e:
                                print(e, flush=True)
                        else:
                            raise RuntimeError(
                                "Failed to retrieve the requested byte range"
                            )
                        f.seek(begin)
                        f.write(content)
                        cols.extend(
                            [grp.column(k).path_in_schema for k in range(lo, hi + 1)]
                        )
                    table = pq.ParquetFile(f, metadata=meta).read_row_group(
                        j, use_threads=False, columns=cols
                    )
                t = table.to_pandas()
                t = t[t.source_id == sid]
                print(sid, name, len(t), list(t.columns), flush=True)
                if len(t):
                    t.to_csv(str(sid) + "_" + name + ".csv", index=False)
                    return


if __name__ == "__main__":
    for sid in [702393458327135360, 2102906461607999488]:
        try:
            download(sid, "RvsEpochParametersSingle")
        except Exception as e:
            print(sid, str(e)[:180], flush=True)
