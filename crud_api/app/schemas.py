from datetime import datetime
from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field


class TarefaCreate(BaseModel):
    titulo: Annotated[str, Field(description='Nome da tarefa', example='Comprar mais frango', max_length=350)]
    descricao: Annotated[str | None, Field(description='Descrição da tarefa', example='Ir no mercado', max_length=350)] = None
    
    prioridade: Annotated[
        int,
        Field(description='Prioridade da tarefa')
    ] = 1
    

class TarefaUpdate(BaseModel):
    titulo: Annotated[
        str | None,
        Field(description='Nome da tarefa', example='Comprar mais frango', max_length=350)
    ] = None
    
    descricao: Annotated[
        str | None,
        Field(description='Descrição da tarefa', example='Ir no mercado', max_length=350)
    ] = None
    
    prioridade: Annotated[
        int | None,
        Field(description='Prioridade da tarefa')
    ] = None
    
    concluida: Annotated[
        bool | None,
        Field(description='Se a tarefa foi concluida')
    ] = None
    
    
class TarefaOut(BaseModel):
    id: int
    titulo: str
    descricao: str | None
    prioridade: int 
    concluida: bool
    created_at: datetime 
    
    model_config = ConfigDict(from_attributes=True)




