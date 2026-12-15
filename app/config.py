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
        "CEI REALIZAR": "18VFbYv5fCFGq9baufxVQLJYlhiJ_7NMA",
        "CEI RODA VIVA": "1lRG33MAdd4MHl2FUW2ic8k9ElAahYSSS",
        "CEI ROMEU E JULIETA": "1QhabZzp1EbbGfd8fG49VxKZz3vvOvygJ",
        "CEI SANTA MARTA": "1P6ZqHcZY00SnCg6PBnxW_eDrnlDqtcis",
        "CEI SÃO TOMÉ": "1T3NLAAYSYZ3jzhA8uE-yhaiDBPCKEcVa",
        "CEI SNOOPY": "1OfPUVIlE1t0MuRwJGn6Zf1e9mpETkxyZ",
        "CEI ULISSES GUIMARÃES": "1Pd5_4pVt3MmnCSu5n6vJyEOGBj2jF3xl",
        "CEI VALE VERDE PROF. MAURICIO SCHMITT": "1xLSLfl0NYkZgcTiHF75ltuxUaYWwyrk1",
        "CEI VIDA MELHOR": "1-seK1OA17oQhW5A8nwy3e_uVt1Ped5DD",
        "CEI VÓ LAURA": "1j7FEb8Hua-XlRY4LTM4LT0K8_dzmEnkJ",
        "CEI VOO LIVRE": "1ls0V76AqgVtlcSYucl128Mx3lNk8wubm",
        "CEI VOVÓ MARIA": "1yEgh-Tk9fMtt_cf9XcFDwBrIPyuGEp9b",
        "CEI VOVÓ DOLORES": "1OSpxc45C4lK2M7Nt1iONp6FEzi5YyMCf",
        "EB ABÍLIO MANOEL DE ABREU": "1jf62Uz-9wL0ulcPRc8SSDJgk6GebU9qH",
        "EB ANTONIETA SILVEIRA DE SOUZA": "1HrKn8JIrIwk5LyrTY_zY-EfJ7wBpakRe",
        "EB FREI DAMIÃO": "1zAxmvyC3ed30lJDM9yjfnlg2n_HbDI3b",
        "EB NERI BRASILIANO MARTINS": "1Axy6kN5eFihWJl_5B7w7oGnZCN55bckf",
        "EB NOSSA SENHORA DE FÁTIMA": "1QDISxXHWxi-rD-ax0-zwN7tKEvpO9Hhk",
        "EB PROF FRANCISCA RAIMUNDA FARIAS DA COSTA": "1g7dIQmT1zmQXz5JSpSxBc6hqp-ih1BV5",
        "EB PROF LAURITA WAGNER DA SILVEIRA": "1Chi9iaT2pTrRa7SQBcti-OKcp23fRsfM",
        "EB PROFª ADRIANA WEINGARTNER": "1cTinKmV1Jq5EaE5rP6DP8MBAZbbZs0qv",
        "EB VIVIANE LAURITA DE QUADROS COELHO": "1FOI-5wd4V8BMy0aBqVIlqrjrpSXFPfJy",
        "EBM PROF MARA LUIZA VIEIRA LIBERATO": "1XJbsbbkCCNvz9Ds6E-r9CWgRROHjdD75",
        "EBM PROF. OSMAR ANTÔNIO VIEIRA": "1qxGqvz3Mehsc6MGuYgpcG0ZDZkq3Pm8V",
        "EBM REINALDO WEINGARTNER": "1zEqV-GPhAyxBuJI_qynZP1zJcXFALQb-",
        "EI DO RINCÃO": "1uoXfDvhge5Q0zwjJUFCRxfTqfaPopPDd",
        "ER ALBARDÃO": "1IekCfVQkOsEDaGok8A4xQr8ebvG3LewY",
        "ER BENTO JOSÉ DO NASCIMENTO": "1wDPEct4LJ07SqWFc8ej20W7G139vPxCH",
        "ER DANIEL CARLOS WEINGARTNER": "1KluiYhtlGUd9jCF4uH3KntELc2j8kG2t",
        "ER ISABEL BOTELHO DE PAULO": "1rU3PKUzwTwtoJCfWo-qetzpfKM67KxnI",
        "ER MANOEL DA SILVA": "17DkTvA_09QgZVjaKF0TzF4oPqKmTqB6s",
        "ER OLGA CERINO": "1r9ykRBsQaMQ_RmT7FNs2WzGsntUHXmPT",
        "FUNDAÇÃO HERMON": "1YemyN5fuLVN5BgGKDP7-YcCkam3VoE43",
        "FUNDAÇÃO FÉ E ALEGRIA DO BRASIL": "1FdGjP4KSmOkYv-bdWYK4FaRVQIMY5XJ6",
        "GE EVANDA SUELLI JUTTEL MACHADO": "11h4w4ark3iugbqpgU6gQwkPK0LvdhqLH",
        "GE GUILHERME WIETHORN FILHO": "1JemCdRyD8Vm_v-IVBJQsO2_xiz0zrrKK",
        "GE NAJLA CARONE GUEDERT": "1lkaLyDeKUIGSmvQl9G_mv0fReJjMblfu",
        "GE PEQUENO PRÍNCIPE": "1lkaLyDeKUIGSmvQl9G_mv0fReJjMblfu",
        "GE PROF MARIA LUZIA DE SOUZA": "1rp52PIrrAKC84kOOpK3Nr99ylNMaeNCL",
        "GE TEREZINHA MARIA ESPÍNDOLA MARTINS": "1lW81MI9B0q-Bx11RcaS17K865O"
    }