with open('streamlit_app/model.py', 'r') as f:
    content = f.read()

old = 'model = load_model_auto(MODEL_PATH)'
new = 'model = load_model_auto()'

if old in content:
    content = content.replace(old, new)
    with open('streamlit_app/model.py', 'w') as f:
        f.write(content)
    print('Model loading call updated!')
else:
    print('Already updated or different format')
