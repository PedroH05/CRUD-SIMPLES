from fastapi import FastAPI
from crud_api.app.routers.tarefas import router as tarefas_router


app = FastAPI(title='CrudAPI')

app.include_router(tarefas_router)



# if __name__ == 'main':
#     import uvicorn
    
#     uvicorn.run('main:app', host='0.0.0.0', port=8000, log_level='info', reload=True)

    
    