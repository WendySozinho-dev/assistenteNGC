from llama_cpp import Llama
import sys
import os
from collections.abc import Iterable
from pathlib import PurePosixPath
import json
from tools.Menu import menu
from tools.Get_input import get_input
from SecondaryFunctions import *



def setings_saver(seting):
	if seting == 'gguf_path':
		'''
		the plan is: create a dictionary that contain a list of gguf path
		the format is: {'LLM_path':['/model1.gguf','/model_n.gguf']}
		in order to organise the code
		'''
		from tools.explorerNGC import explorerNGC
		app = explorerNGC()
		NGC_init = app.run()
		if NGC_init is not None:
			new_list=[]
			new_list.append(NGC_init)
			with open('NGC_init.json','w', encoding = 'utf-8') as f:
				json.dump({'LLM_path':new_list}, f, ensure_ascii = False, indent = 4)

def setings_loader():
	try:
		with open('NGC_init.json','r') as f:
			setings = json.load(f)
	except FileNotFoundError:
		warning("there is no setimgs file 'NGC_init.json' in your storage")
		return ('None','empty')
	except Exception as E:
		warning(f'error {E} ocurred while trying to load NGC_init.json')
		return ('None','empty')
	else:
		setings['None']='1'
		return ('1',setings)
		


########################################################
#						Main Code						#
########################################################
if __name__=='__main__':
	commands = ('quit','load model','select a model path','setings')
	setings = {}
	# loading setings saved in NGC_init.json
	cache = setings_loader()
	setings['None']= cache[0]
	setings['setings']=cache[1]


	while True:
		menu(items = commands)
		user_input = get_input(item_type = int, message = 'type the command number')

		if user_input == 1:
			print('goodbye')
			sys.exit()

		elif user_input == 2:
			model_path = ''
			if setings['None'] == 'None':
				warning('looks like you dont have a config file, let us create one\npleasse open select a gguf model from your storage\npress [enter]')
				input()
				setings_saver('gguf_path')
				setings['None'] = '1'
			else:
				# preparing the model_details
				llm_name = extract_model_names(setings['setings']['LLM_path'])
				menu(items = llm_name, header = 'select a model')
				while True:
					user_input = get_input(item_type = int, message = 'type the models number, type 0 to cancel    ')
					if user_input < 0 or user_input > len(llm_name):
						warning('invalid option, try again')
					elif user_input >=0 and user_input <= len(llm_name):
						break
				if user_input >0:
				# loading the model
				model = load_model(setings['model_details'])


		if user_input == 3:
			setings_options = ('model options','save options','load options')
			menu(items=setings_options,header = 'options')
			while True:
				pass
				

