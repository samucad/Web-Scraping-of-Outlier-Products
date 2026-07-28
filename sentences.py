import calc
import host

from test import result

import pandas as pd #type: ignore
from sentence_transformers import SentenceTransformer, util #type: ignore
from tqdm import tqdm
import numpy as np #type: ignore

dataframe = pd.DataFrame(result)
print(dataframe.head(5))

print('Carregando modelo...\n')
model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

sentences = dataframe.iloc[:,0].tolist()

embeddings = model.encode(sentences)
embedding_busca = model.encode(['Nintendo Switch Usado',
                                'Switch V1 Usado',
                                'Switch Usado',
                                'Switch Lite Usado',
                                'Nintendo Switch Lite Usado',
                                'Switch Lite Usado'
                                'nintendo switch usado',
                                'switch v1 Usado',
                                'switch usado',
                                'switch lite usado',
                                'nintendo switch lite usado',
                                'switch lite usado'])

similarities = model.similarity(embedding_busca, embeddings)

similarities_list = similarities.tolist()

for i, p in enumerate(similarities.max(dim=0).values):
#    print(sentences[i], float(p), '\n')
    result[i]['accuracy'] = float(p)
    print(f'{result[i]['nome']} | {result[i]['accuracy']:.2f}')

result = calc.calc_min_value(result)

for n in result:
    print(f'{n['nome']} | {n['accuracy']:.2f}')

for i in result:
    host.adicionar_produto(i['nome'], i['preco'], i['accuracy'], i['link'])