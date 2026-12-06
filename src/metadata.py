from pathlib import Path
import pandas as pd


#  Consigo la raiz del proyecto ROOT, cargo excel y convierto en DataFrame.

def load_metadata() -> pd.DataFrame:
    ROOT = Path(__file__).parent.parent

    excel_path = ROOT / "data" / "Ivanova-meta.xlsx"

    if not excel_path.exists():
        raise FileNotFoundError("El archivo de metadatos no existe.")

    df = pd.read_excel(excel_path)

    return df


def validate_identifiers(df: pd.DataFrame) -> None:

    # Contar identificadores únicos.
    unique_identifiers = df['Identifier'].nunique()

    # Contar identificadores duplicados.
    duplicate_identifiers = df['Identifier'].duplicated().sum()


    # Mostrar los resultados.
    print("Identificadores únicos:", unique_identifiers)
    print("Identificadores duplicados:", duplicate_identifiers)


    pass

def inspect_domains(df: pd.DataFrame) -> None:

    # Mostrar la edad mínima y máxima.
    print("Edad mínima:", df['Age'].min())
    print("Edad máxima:", df['Age'].max())

    # Mostrar el MMSE mínimo y máximo.
    print("MMSE mínimo:", df['MMSE'].min())
    print("MMSE máximo:", df['MMSE'].max())

    # Mostrar la escolaridad mínima y máxima.
    print("Escolaridad mínima:", df['Schooling years'].min())
    print("Escolaridad máxima:", df['Schooling years'].max())

    pass

if __name__ == "__main__":

    df = load_metadata()

    print("Dimensiones:", df.shape)
    print("Columnas:", df.columns.tolist())
    print("\nTipos de datos:")
    print(df.dtypes)
    print("\nValores ausentes:")
    print(df.isna().sum())
    print("\nFilas duplicadas:", df.duplicated().sum())

    validate_identifiers(df)
    inspect_domains(df)