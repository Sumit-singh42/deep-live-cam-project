import urllib.request
import ssl
import sys

def download_with_progress(url, filename):
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    def reporthook(blocknum, blocksize, totalsize):
        readsofar = blocknum * blocksize
        if totalsize > 0:
            percent = readsofar * 1e2 / totalsize
            sys.stdout.write("\r%5.1f%% %*d / %d" % (
                percent, len(str(totalsize)), readsofar, totalsize))
            sys.stdout.flush()

    print(f"Downloading {filename}...")
    urllib.request.urlretrieve(url, filename, reporthook=reporthook)
    print("\nDone.")

download_with_progress("https://huggingface.co/hacksider/deep-live-cam/resolve/main/GFPGANv1.4.pth", "models/GFPGANv1.4.pth")
download_with_progress("https://huggingface.co/hacksider/deep-live-cam/resolve/main/inswapper_128_fp16.onnx", "models/inswapper_128_fp16.onnx")
