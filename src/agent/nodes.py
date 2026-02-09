"""LangGraph agent nodes for hotel room service."""

from typing import Dict, Any
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AgentNodes:
    """Agent nodes for processing conversation flow."""

    def __init__(self, db_manager, llm, tools):
        self.db = db_manager
        self.llm = llm
        self.tools = tools

    # ------------------------------------------------------------------
    def process_user_input(self, state: Dict[str, Any]) -> Dict[str, Any]:
        user_message = state.get("messages", [])[-1].content
        session_id = state.get("session_id")

        if session_id:
            self.db.add_message_to_session(session_id, "user", user_message)

        return state

    # ------------------------------------------------------------------
    def search_and_validate_menu(self, state: Dict[str, Any]) -> Dict[str, Any]:
        return state

    # ------------------------------------------------------------------
    def determine_next_action(self, state: Dict[str, Any]) -> Dict[str, Any]:
        user_msg = state.get("messages")[-1].content.lower().strip()

        if any(word in user_msg for word in [
            "vada", "pav", "bhaji", "omelette", "combo", "tea",
            "sandwich", "juice", "thali", "biryani", "paneer"
        ]):
            state["next_action"] = "confirm_order"

        elif user_msg in ["yes", "confirm", "ok", "y"]:
            state["next_action"] = "create_order"

        else:
            state["next_action"] = "clarify"

        return state

    # ------------------------------------------------------------------
    def generate_response(self, state: Dict[str, Any]) -> Dict[str, Any]:
        session_id = state.get("session_id")
        user_msg = state.get("messages")[-1].content.lower().strip()

        if user_msg in ["hi", "hey", "hello"]:
            reply = "Welcome to Room Service! How may I assist you today?"

        elif "breakfast" in user_msg:
            reply = (
                "Sure! We have Breakfast Combo, Vada Pav, Pav Bhaji, and Chicken Omelette. "
                "What would you like?"
            )

        elif "veg" in user_msg and "menu" in user_msg:
            reply = "We have Veg Thali and Deluxe Veg Thali available. What would you like?"

        elif any(word in user_msg for word in [
            "vada", "pav", "bhaji", "omelette", "combo", "tea",
            "sandwich", "juice", "thali", "biryani", "paneer"
        ]):
            reply = f"Great choice. {state.get('messages')[-1].content}. Shall I confirm the order?"

        elif user_msg in ["yes", "confirm", "ok", "y"]:
            reply = "✓ Order confirmed. Your order will arrive in 20 minutes!"

        else:
            reply = "Could you please tell me what you'd like to order?"

        if session_id:
            self.db.add_message_to_session(session_id, "assistant", reply)

        state["agent_response"] = reply
        return state

    # ------------------------------------------------------------------
    def create_order(self, state: Dict[str, Any]) -> Dict[str, Any]:
        guest_id = state.get("guest_id")

        order_data = {
            "order_id": f"ORD_{guest_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}",
            "guest_id": guest_id,
            "items": [],
            "total_amount": 0,
            "status": "confirmed"
        }

        self.db.create_order(order_data)

        state["order_created"] = True
        state["order_id"] = order_data["order_id"]
        state["order_total"] = 0

        return state
