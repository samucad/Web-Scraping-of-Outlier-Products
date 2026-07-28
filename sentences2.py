import time
import calc
import host

import pandas as pd #type: ignore
from sentence_transformers import SentenceTransformer, util #type: ignore
from tqdm import tqdm
import numpy as np #type: ignore

def url_(url_dict_) -> int:
    for i in url_dict_:
        if i['url'] == 'switch': return 0
    
        elif i['url'] == 'ps3': return 1

        elif i['url'] == 'ps4': return 2

        elif i['url'] == 'xbox': return 3 

        elif i['url'] == 'xbox-360': return 4

        elif i['url'] == 'xbox-one': return 5
        
    return -1



def accuracy_model(data):
    print('Carregando modelo...\n')
    model = SentenceTransformer('sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2')

    temp_list = [dict_['nome'] for dict_ in data]

    sentences = temp_list

    termos_consoles_usados = [
        [
        "nintendo switch usado",
        "nintendo switch oled usado",
        "nintendo switch lite usado",
        "nintendo switch v2 usado",
        "nintendo switch v1 desbloqueado usado",
        "nintendo switch original usado",
        "console nintendo switch usado",
        "nitendo switch usado",
        "nintendo swith usado",
        "switch oled 64gb usado",
        "switch lite de segunda mao",
        "joy con nintendo switch usado",
        "dock nintendo switch usado",
        "nintendo switch usado com jogos",
        "nintendo switch semi novo"
        ],
        
        [
        "ps3 usado",
        "playstation 3 usado",
        "ps3 desbloqueado usado",
        "ps3 super slim usado",
        "ps3 slim usado",
        "ps3 antigo usado",
        "console ps3 usado",
        "ps3 500gb usado",
        "ps3 160gb usado",
        "ps3 com dois controles usado",
        "ps3 cheio de jogos usado",
        "pleisteichon 3 usado",
        "play 3 usado",
        "ps3 completo usado",
        "ps3 semi novo"
        ],
        
        [
        "ps4 usado",
        "playstation 4 usado",
        "ps4 slim usado",
        "ps4 pro usado",
        "ps4 fat usado",
        "ps4 1tb usado",
        "ps4 slim 500gb usado",
        "console ps4 usado",
        "playstation 4 pro usado",
        "play 4 usado",
        "ps4 baratinho usado",
        "ps4 semi novo",
        "controle ps4 original usado",
        "ps4 usado com jogos midia fisica"
        ],
        
        [
        "xbox usado",
        "console xbox usado",
        "xbox series s usado",
        "xbox series x usado",
        "xbox original usado",
        "xbox controle usado",
        "ixbox usado",
        "x-box usado",
        "x box usado",
        "xbox semi novo"
        ],
    
        [
        "xbox 360 usado",
        "xbox 360 desbloqueado usado",
        "xbox 360 slim usado",
        "xbox 360 super slim usado",
        "console xbox 360 usado",
        "xbox 360 com kinect usado",
        "xbox 360 rgh usado",
        "xbox 360 4gb usado",
        "xbox 360 hd 250gb usado",
        "xbox360 usado",
        "x box 360 usado",
        "xbox 360 completo usado",
        "xbox 360 semi novo"
        ],

        [
        "xbox one usado",
        "xbox one s usado",
        "xbox one x usado",
        "xbox one fat usado",
        "console xbox one usado",
        "xbox one 1tb usado",
        "xbox one digital edition usado",
        "x box one usado",
        "xboxone usado",
        "xbox one semi novo"
        ]
    ]

    url = url_(data)

    embeddings = model.encode(sentences)
    embedding_busca = model.encode(termos_consoles_usados[url])

    similarities = model.similarity(embedding_busca, embeddings)

    similarities_list = similarities.tolist()

    for i, p in enumerate(similarities[0]):
    #    print(sentences[i], float(p), '\n')
        data[i]['accuracy'] = float(p)
        print(f'{data[i]['nome']} | {data[i]['accuracy']:.2f}, !!!!!!!!!!!!!##############')

    result = calc.calc_min_value(data)

    for n in result:
        print(f'{n['nome']} | {n['accuracy']:.2f}')

    return result