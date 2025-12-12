print("Program starting.")
print("This program can copy a file")
source=input("Insert source filename: ").strip()
destination=input("Insert destination filename: ").strip()
with open(source, 'r',encoding='utf-8') as src:
    content=src.read()
with open(destination, 'w', encoding='utf-8') as dst:
        dst.write(content)
print(f"Reading file '{source}' content.") 
print("File content ready in memory.") 
print(f"Writing content into file '{destination}'.")      
print("Copying operation complete.")
print("Program ending.")
