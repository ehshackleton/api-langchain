import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()  # lee .env
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)  # puedes usar gpt-4o, gpt-4.1, etc.

prompt = ChatPromptTemplate.from_messages([
    ("system",
     "Eres un creador de contenido profesional. "
     "Respetas el tono pedido y estructuras el texto de forma clara."),
    ("user",
     "Crea un {tipo} sobre el tema: '{tema}'.\n"
     "Tono: {tono}\n"
     "Longitud aproximada: {longitud}\n"
     "Incluye un título atractivo y subtítulos cuando tenga sentido.")
])

chain = prompt | llm | StrOutputParser()

def generar(tipo, tema, tono="neutral", longitud="media"):
    return chain.invoke({"tipo": tipo, "tema": tema, "tono": tono, "longitud": longitud})

if __name__ == "__main__":
    tipo = input("Tipo de pieza (blog/tuit/descripcion/etc): ").strip()
    tema = input("Tema: ").strip()
    tono = input("Tono (amigable/profesional/divertido/etc): ").strip() or "neutral"
    longitud = input("Longitud (corta/media/larga): ").strip() or "media"

    resultado = generar(tipo, tema, tono, longitud)
    print("\n--- CONTENIDO GENERADO ---\n")
    print(resultado)
