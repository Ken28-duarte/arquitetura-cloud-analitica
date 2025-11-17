import pandas as pd

def process_data(file_path):
    df = pd.read_csv(file_path)
    df['Desvio'] = df['Previsto'] - df['Real']
    df.to_csv('output.csv', index=False)
    print('Processamento concluído.')

if __name__ == '__main__':
    process_data('dados.csv')