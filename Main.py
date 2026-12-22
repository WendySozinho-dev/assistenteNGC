from llama_cpp import Llama
import sys
import json
from tools.Menu import menu
from tools.Get_input import get_input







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

def setings_saver(seting):
	if seting == 'gguf_path':
		from tools.ExplorerNGC import explorerNGC
		app = explorerNGC()
		NGC_init = app.run()
		if NGC_init is not None:
			with open('NGC_init','w', encoding = 'utf-8') as f:
				json.dump({'gguf_path':NGC_init}, f, ensure_ascii = False, indent = 4,)


########################################################
#						Main Code						#
########################################################
if __name__=='__main__':
	commands = ('quit','load model','select a model path','setings')
	setings = {}
	# loading setings saved in NGC_init.json
	try:
		with open('NGC_init.json','r') as f:
			setings = json.load(f)
	except FileNotFoundError:
		warning("there is no setimgs file 'NGC_init.json' in your storage")
		setings['None']='None'
	except Exception as E:
		warning(f'error {E} ocurred while trying to load NGC_init.json')
	else:
		setings['None']='1'
		


	while True:
		menu(items = commands)
		user_input = get_input(mensagem = 'type the command number')

		if user_input == 1:
			print('goodbye')
			sys.exit()

		elif user_input == 2:
			model_path = ''
			if setings['None'] == 'None':
				warning('looks like you dont have a config file, let us create one\npleasse open select a gguf model from your storage\npress [enter]')
				input()

