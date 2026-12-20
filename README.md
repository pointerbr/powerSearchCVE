# powerSearchCVE
O Vuln-Search é uma ferramenta desenvolvida em Python para pesquisar e consultar informações sobre vulnerabilidades de segurança.
Seu objetivo é centralizar pesquisas em diferentes fontes públicas de inteligência, permitindo localizar vulnerabilidades por identificador CVE, nome de tecnologia, serviço ou produto.
A ferramenta utiliza uma interface de linha de comando (CLI).

### instalação

git clone https://github.com/pointerbr/powerSearchCVE

### entre no diretório da ferramenta
cd VulnSearch

### permita a execução
chmod +x Vuln-search.py

### A verificação dos comandos use 
./vulnsearch.py --help


# comandos

O comando /CVE permite consultar uma vulnerabilidade pelo identificador oficial.
./vulnsearch.py CVE IDENTIFICADOR

por exemplo
./vulnsearch.py CVE CVE-2026-109618

Identificador CVE.
Pontuação CVSS.
Classificação de gravidade.
Descrição.
Data de publicação.
Data da última modificação.
Referência na NVD

O parâmetro -V ativa o modo detalhado (Verbose).
./vulnsearch.py CVE -V CVE-2026-109618

as informações que ele informa:
Descrição completa.
CVSS.
Vetor CVSS.
CWE.
Referências externas.
Informações de publicação e atualização

O comando Search permite pesquisar vulnerabilidades por palavras-chave.

por exemplo 
./vulnsearch.py Search NetBIOS

./vulnsearch.py Search SMB

./vulnsearch.py Search Apache

O parâmetro -L define a quantidade máxima de resultados.

./vulnsearch.py Search NetBIOS -L 100

./vulnsearch.py Search SMB -L 50

O limite permitido nesta versão é de 1 a 200 resultados para pesquisas de CVEs.

O comando Zero-day consulta o catálogo de vulnerabilidades exploradas da CISA (KEV).

./vulnsearch.py Zero-day NetBIOS

./vulnsearch.py Zero-day SMB

./vulnsearch.py Zero-day NetBIOS -L 20

Identificador CVE.
Nome da vulnerabilidade.
Fabricante.
Produto.
Data de inclusão no catálogo.
Prazo de correção.
Descrição.
Indicação de uso conhecido em campanhas de ransomware.



# as próximas atualizações:
1.1 Planejada: integração com Exploit-DB
1.2 Planejada: banco de dados local
1.3 Planejada: classificação de zero-days
2.0 Planejada: sistema ampliado de inteligência