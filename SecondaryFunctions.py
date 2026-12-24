from collections.abc import Iterable
from pathlib import PurePosixPath
import json

def normalizar_caminhos(valor) -> list[str]:
    if not valor:
        return []
    if isinstance(valor, (str, bytes)):
        return [valor]
    if isinstance(valor, Iterable):
        return [item for item in valor if item]
    return [str(valor)]



def load_model(model_details):

	model = Llama(

	model_path = model_details['model_path'],
	n_ctx = model_details['n_ctx'],
	n_threads = model_details['n_threads'],
	n_threads_batch = model_details['n_threads_batch'],
	verbose = model_details['verbose'],
	chat_format = model_details['chat_format']
  )
	return model
def error(txt):
	print(f'error \033[31m{txt}\033[m ocurred')

def success(txt):
	print(f'\033[32m{txt}\033[m')

def warning(txt):
	print(f'warning, \033[33m{txt}\033[m')

def generate_tokens(
	temperature,
	history,
	llm
):
	Answer = IA.create_chat_completion(
	messages=histiry,
	max_tokens=1024,
	temperature= IA_temperature,     # Mantém o modelo focado no código
	repeat_penalty=1.18,   # Penaliza palavras repetidas (acaba com os loops!)
	stream = True
  )





def extract_model_names(paths: Iterable[str] | None) -> tuple[str, ...]:
    if not paths:
        return ()

    names: list[str] = []
    for path in paths:
        if not path:
            continue
        names.append(PurePosixPath(path).stem)

    return names




