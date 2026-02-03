from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from crud_api.app.db import get_db
from crud_api.app.models import Tarefa
from crud_api.app.schemas import TarefaCreate, TarefaOut, TarefaUpdate

router = APIRouter()

@router.post(
    '/',
    summary='Cria uma nova tarefa',
    status_code=status.HTTP_201_CREATED,
    response_model=TarefaOut
)
def post(payload: TarefaCreate, db: Session = Depends(get_db)) -> TarefaOut:
    tarefa = Tarefa(
        titulo=payload.titulo,
        descricao=payload.descricao,
        prioridade=payload.prioridade,
        concluida=False,
    )
    
    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)
    
    return tarefa 

@router.get(
    '/',
    summary='Lista todas as tarefas',
    status_code=status.HTTP_200_OK,
    response_model=list[TarefaOut],
)
def get(db: Session = Depends(get_db)) -> list[TarefaOut]:
    tarefas = db.query(Tarefa).all()
    
    return tarefas 


@router.get(
    "/{id}",
    summary="Busca tarefa pelo ID",
    status_code=status.HTTP_200_OK,
    response_model=TarefaOut,
)
def get_by_id(id: int, db: Session = Depends(get_db)) -> TarefaOut:
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()

    if not tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tarefa não encontrada no ID: {id}",
        )

    return tarefa


@router.patch(
    "/{id}",
    summary="Atualizar tarefa pelo ID",
    status_code=status.HTTP_200_OK,
    response_model=TarefaOut,
)
def patch_by_id(
    id: int, 
    payload: TarefaUpdate,
    db:Session = Depends(get_db),
)-> TarefaOut:
    
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()
    
    if not tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Tarefa não encontrada no ID: {id}",
        )
        
    if payload.titulo is not None:
        tarefa.titulo = payload.titulo

    if payload.descricao is not None:
        tarefa.descricao = payload.descricao

    if payload.prioridade is not None:
        tarefa.prioridade = payload.prioridade

    if payload.concluida is not None:
        tarefa.concluida = payload.concluida

    db.commit()
    db.refresh(tarefa)

    return tarefa
        

@router.delete(
    "/{id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_by_id(id: int, db: Session = Depends(get_db)):
    tarefa = db.query(Tarefa).filter(Tarefa.id == id).first()

    if not tarefa:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tarefa não encontrada",
        )

    db.delete(tarefa)
    db.commit()

