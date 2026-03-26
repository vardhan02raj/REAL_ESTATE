# from fastapi import APIRouter
# from schemas.request import ChatRequest
# from schemas.response import ChatResponse
# from agents.conversation_agent import ConversationAgent

# from agents.conversation_agent import ConversationAgent
# from agents.intent_agent import IntentAgent
# from agents.action_agent import ActionAgent
# from agents.response_agent import ResponseAgent

# router = APIRouter()

# conv_agent = ConversationAgent()
# intent_agent = IntentAgent()
# action_agent = ActionAgent()
# response_agent = ResponseAgent()

# # @router.post("/chat", response_model=ChatResponse)
# # def chat(req: ChatRequest):
# #     message = conv_agent.handle(req.message)
# #     data = intent_agent.process(message)
# #     properties = action_agent.execute(data)
# #     reply = response_agent.generate(data.get("intent"), data, properties)

# #     return {
# #         "reply": reply,
# #         "properties": properties
# #     }

# # just temporarily the chat route 

# # @router.post("/chat", response_model=ChatResponse)
# # def chat(req: ChatRequest):
# #     message = conv_agent.handle(req.message)
# #     data = intent_agent.process(message)

# #     print("DEBUG NLP OUTPUT:", data)   # 👈 ADD THIS

# #     properties = action_agent.execute(data)
# #     reply = response_agent.generate(data.get("intent"), data, properties)

# #     return {
# #         "reply": reply,
# #         "properties": properties
# #     }

# from fastapi import HTTPException
# conversation_agent = ConversationAgent()

# @router.post("/chat")
# def chat(request: ChatRequest):
#     try:
#         result = conversation_agent.handle(request.message)
#         return result

#     except Exception as e:
#         print("🔥 ERROR:", str(e))
#         raise HTTPException(status_code=500, detail=str(e))

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel
from agents.conversation_agent import ConversationAgent
from repositories.property_repository import find_properties

router = APIRouter()

# ✅ create instance
conversation_agent = ConversationAgent()


class ChatRequest(BaseModel):
    message: str


@router.post("/chat")
def chat(request: ChatRequest):
    try:
        return conversation_agent.handle(request.message)

    except Exception as e:
        print("🔥 ERROR:", str(e))
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/properties/buy")
def get_buy_properties(
    city: str | None = None,
    locality: str | None = None,
    budget: int | None = Query(default=None, ge=0),
    bhk: int | None = Query(default=None, ge=1),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=12, ge=1, le=50),
):
    skip = (page - 1) * limit
    properties = find_properties(
        {
            "listing_type": "buy",
            "city": city,
            "locality": locality,
            "budget": budget,
            "bhk": bhk,
        },
        skip=skip,
        limit=limit,
    )
    return {"properties": properties, "page": page}


@router.get("/properties/rent")
def get_rent_properties(
    city: str | None = None,
    locality: str | None = None,
    budget: int | None = Query(default=None, ge=0),
    bhk: int | None = Query(default=None, ge=1),
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=12, ge=1, le=50),
):
    skip = (page - 1) * limit
    properties = find_properties(
        {
            "listing_type": "rent",
            "city": city,
            "locality": locality,
            "budget": budget,
            "bhk": bhk,
        },
        skip=skip,
        limit=limit,
    )
    return {"properties": properties, "page": page}
