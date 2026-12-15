import os

class Config:
    """
    Classe de configuração centralizada.
    Armazena constantes, chaves de API e mapeamentos de diretórios.
    """
    
    # Chave secreta para assinatura de sessões
    SECRET_KEY = os.environ.get('SECRET_KEY') or os.urandom(24)
    
    # Configurações de Upload
    MAX_CONTENT_LENGTH = 10 * 1024 * 1024 * 1024 
    UPLOAD_FOLDER = os.path.join(os.getcwd(), 'session_data')

    # Google Apps Script (substitui a API do Drive / Service Account)
    APPS_SCRIPT_URL = os.environ.get('APPS_SCRIPT_URL', '')
    APPS_SCRIPT_TOKEN = os.environ.get('APPS_SCRIPT_TOKEN', '')
    DRIVE_ROOT_FOLDER_ID = os.environ.get('DRIVE_ROOT_FOLDER_ID', '12kUpMJ93Uv9sxKQVUJZsMvOkoW_1xU21')

    # Mapeamento de Escolas para IDs de Pastas do Google Drive
    FOLDER_MAP = {
        "ASSOCIAÇÃO JOÃO PAULO II": "19p4G-mvdknJGQK4B7rJZwLJDg46tBldG",
        "CAIC - PROF FEBRONIO TANCREDO DE OLIVEIRA": "1b9rLwPr8cdBHMMddDRqrsI86VUOvvWQU",
        "CEI AMIGUINHOS DA COMUNIDADE": "1DGUyON3ozAfWeKdHvTVBrEPn9ESoFbx9",
        "CEI ANJINHO DA GUARDA": "13XE0xcyIN8hwDItOdEm-FgaIUiSEAwG0",
        "CEI APRENDER BRINCANDO": "1mQ01kdzzY_tOVPXTVwJj6SwfDut0TTEi",
        "CEI AQUARELA": "1ubCP2fEXJkAL8Vsn7DsmrVgkx9U8Krx7",
        "CEI BOLINHAS DE SABÃO": "184BMHKbMYQt31QUebKlFvF-30Yc9G-CM",
        "CEI CAIC": "1-YVT1sGcIYt_4iPf5ilC0XgD7UEB9zcW",
        "CEI CAMINHO DO APRENDER": "1lyUuscAbYh8fVlCy4-BEDk7A-onrWnll",
        "CEI CAMINHO DA IMAGINAÇÃO": "1VxDoLvAjZIeggTCbjLMGpMBrvKD5BVe4",
        "CEI CANARINHO": "11D3ZQq2zQOoglLZl7uUh_Bj6TNUYx_fT",
        "CEI CHAPEUZINHO VERMELHO": "1i2MRCUjRtSvvSxg2J2KxGAWZPZy5n66E",
        "CEI CIRANDA COLORIDA": "1GW4oBIstJ3TaXqc4Q8sKq4sR620iVNw-",
        "CEI CONVIVER": "1uEhxXz4HCIjlH2AuhEjSRIAlMLKrjP40",
        "CEI CRIANÇA FELIZ": "1nwXaDJ-Hsjwle1i8G55XkucEk_Ads0gh",
        "CEI DONA MARICOTA": "11brefWiapamiPCX11cBdGpZWztv4nhIT",
        "CEI ESPAÇO CRIATIVO": "1YhRHKURVw80dobsfYK7ilbXzSadU2E7Z",
        "CEI ESTRELA DO MAR PROF REGINA CAETANA DA SILVEIRA": "1rlI0GpiNNSoUr05ETdgaiia3qIbBbFUN",
        "CEI ESTRELINHA": "1kc_cLjprULibhURu41fTsY00x0KGSSJn",
        "CEI FLORZINHA AZUL": "1s4udzdxFsT8MsLUZjzthwyAeWdczFS34",
        "CEI FORMIGUINHAS": "1Z0oTS4iccCelF-XfmrFtI9V5CIvwjOUr",
        "CEI FILHOS DA TERRA": "1Z2jS0_gA3sRhB283mcHszoR-p_MWmMBV",
        "CEI INOVAÇÃO": "1YjH31GXo7QmTKfWNIYqaIqPFLKiB5C_f",
        "CEI INTERAÇÃO": "1qSTxcV7ZRBzufSPzhqMWrWGN1Ir2B-6F",
        "CEI JOSÉ MIGUEL FERREIRA": "16ttAGzwKk5L_rnPc-yRJf82_jH-rwOcf",
        "CEI MUNDO ENCANTADO": "15rST2cb2g7j5IGvlW9kRsv3u4wuHf0Xy",
        "CEI MUNDO MÁGICO": "1nxed8_XUCF6LTqXIY2WjD1XE7LiNb8a9",
        "CEI MARIA DOS SANTOS SILVA": "1k9UpA_lXNypqGHmDOBQ-8tKak3oUHTGC",
        "CEI MARIA JOSÉ DE MEDEIROS": "1cXVwqrxiq56moKwKnbZSzuD2eE1shgGU",
        "CEI NOVA ESPERANÇA": "1ugqLsFCzAKtPVNVscUY6JuXbMLBt0qze",
        "CEI NOVA GERAÇÃO": "15ViehWdF_aHv1YdmnIZCHxHhwwLSShJt",
        "CEI PADRE RÉUS": "13epOE6_AW11-j-o2yYokE-I-Y1kwmt_1",
        "CEI PARAÍSO": "1ItSyvkGAtAeMIcK8kAtU0Z91GRrrrsw5",
        "CEI PARAÍSO DO AMOR": "1MFaA-ragnYKCAPRRolXGa15G9gWesYXg",
        "CEI PRIMEIROS PASSOS": "1RyqX3YrtonfdqTwqPw0ZJEs1IuyYBT9D",
        "CEI PROF ARGEMIRA DE FARIAS DA SILVEIRA": "1O9STslOb1j8URGIrtsIbLqtV7S_O0v-3",
        "CEI PROF AURORA DA SILVA LOPES": "1SP4dUI_TQtJdn3viTxfPaxHeklp9Mtn5",
        "CEI PROF INÊS MARTA DA SILVA": "134wEAdBM7o71KJk_QBqnli6lKuV7yJmH",
        "CEI PROF PAULO BRAULIO GOULART": "1vvbd_GqZTPEyCcNpErC13sEOXEjwTBmt",
        "CEI REALIZAR": "1XjoBKDU0cp4AmCKq4YfR-L-MpeYmG6gZ",
        "CEI RODA VIVA": "1d-Yyp7dG77GcIfbfLl80kZ54dI8hQLjm",
        "CEI ROMEU E JULIETA": "1cDzd5FdGg96DzZA9uWSO5bytLhfqUMBR",
        "CEI SANTA MARTA": "1SRa-BloTjltMlTfMnIOxhk2APiXwyPD2",
        "CEI SÃO TOMÉ": "16lAIQuHMkWz_R_NRbZ517fntJWQrZMTl",
        "CEI SNOOPY": "1wO3zYTfszoJY2sWLWFX7vFxUO7VBZ8dl",
        "CEI ULISSES GUIMARÃES": "1a8NHkVW9CmZmiF4d4rJLJvkFGjfS7j4X",
        "CEI VALE VERDE PROF. MAURICIO SCHMITT": "1N52QSgfdy3vhEHE6UqWxT_qZ-qFyIPcZ",
        "CEI VIDA MELHOR": "14fAJX6Fm8wQgkgvhuy6sZRHF0B5857u0",
        "CEI VÓ LAURA": "1U7V-23QiyG7j4KHUJ0_jB4rw4-BnP0Cp",
        "CEI VOO LIVRE": "1dPGRQH9fjM52tD7pGAZ671JDkJkm532X",
        "CEI VOVÓ MARIA": "1T5TTN7uNDr17Zs2kIlj_DW0z_CnBipmt",
        "CEI VOVÓ DOLORES": "1J1NT1SrM1H4l32um4v-sIzdBwEppoPrJ",
        "EB ABÍLIO MANOEL DE ABREU": "1B1rc61ao6jGYc5lx8S5v2zG6Tcj7jAMK",
        "EB ANTONIETA SILVEIRA DE SOUZA": "17DzosmvTVTMJsCrwn-ZX9-45qMQhwIxW",
        "EB FREI DAMIÃO": "1zQx5U-zsOfSfmnTUo30Ffh1k7Qp2yzy8",
        "EB NERI BRASILIANO MARTINS": "1kIVVdS-qS-h7wPCkIpxEcUw8WgBbo656",
        "EB NOSSA SENHORA DE FÁTIMA": "1KYAyTdSVVjU9ZNh2J0l63eU6b1cLVvKB",
        "EB PROF FRANCISCA RAIMUNDA FARIAS DA COSTA": "19CPUW5k1dK2iY2t5WiohciA7GL7iagfq",
        "EB PROF LAURITA WAGNER DA SILVEIRA": "1H98U2UiW-2FEVPbsnUiKOGRS2dg5k1uq",
        "EB PROFª ADRIANA WEINGARTNER": "1e-rtvJqKFMedGXJlD9l-UkUE1pcFyjCl",
        "EB VIVIANE LAURITA DE QUADROS COELHO": "1EmA2TF4aRXZFiOtc1RPCCTa4nG7QqwA8",
        "EBM PROF MARA LUIZA VIEIRA LIBERATO": "1igrWoX699aboGZ86LGiivRRg-7fBul_T",
        "EBM PROF. OSMAR ANTÔNIO VIEIRA": "1oF0F0mnotfaEe72OPgQYETerJSGvv2pB",
        "EBM REINALDO WEINGARTNER": "1UpN4_iJ6pc6ETMDGhgEGPi2DAVL45-y5",
        "EI DO RINCÃO": "18-JqrK_DfuSvfTFpWgiAmEQUMtTCArw_",
        "ER ALBARDÃO": "14aZayeFnpD8qKhgqMNltltw_BFtGivqt",
        "ER BENTO JOSÉ DO NASCIMENTO": "1E2UE8ne44jaAlJ2LuBoZs-kaxDWwEioa",
        "ER DANIEL CARLOS WEINGARTNER": "12i7OyObNXdQLvtR6dTa7JEJfjk_9i7qr",
        "ER ISABEL BOTELHO DE PAULO": "1_vmcQugDurwQfSvAhqIVPeM4j4ILgGCm",
        "ER MANOEL DA SILVA": "1RVyCidQyRewBbk-s0H4-Lp1WyhSCh2Au",
        "ER OLGA CERINO": "14WYgP_R9I9CfKNshUkGYGXZS8dOFmyCf",
        "FUNDAÇÃO HERMON": "COLE_AQUI_O_ID_DA_PASTA",
        "FUNDAÇÃO FÉ E ALEGRIA DO BRASIL": "1pKN8Ukf9fiInysN-r94z91XkI8z-mM5b",
        "GE EVANDA SUELLI JUTTEL MACHADO": "1cmyPQeZP3fF2BUS85Y8cx5CcA0jvGjvv",
        "GE GUILHERME WIETHORN FILHO": "1DR0o8J1DYkQLgigWTzjgDNgk54uVvvRz",
        "GE NAJLA CARONE GUEDERT": "1EJLUQoiiTpOw6QAbMBokUlyRjdUQLWaL",
        "GE PEQUENO PRÍNCIPE": "1v3pwUajWs28jRCqa6Hl0ruNqeac8gSxV",
        "GE PROF MARIA LUZIA DE SOUZA": "1Jii-YViEMEcP6kCtgNZ_dHACizLMuNQU",
        "GE TEREZINHA MARIA ESPÍNDOLA MARTINS": "1qOpWETmx8J0Q3R6QCfbKmTWGDpDfyCCB"
    }