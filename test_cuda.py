import onnxruntime as ort
import warnings
warnings.filterwarnings('ignore')

try:
    session = ort.InferenceSession("models/inswapper_128_fp16.onnx", providers=['CUDAExecutionProvider'])
    print("Session created. Active providers:")
    print(session.get_providers())
except Exception as e:
    print(f"FAILED: {e}")
