package com.mmanthusi.ollama10.CONTROLLER;

import com.mmanthusi.ollama10.MODEL.Message;
import jakarta.servlet.http.HttpSession;
import org.springframework.ai.chat.model.ChatModel;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;

import java.util.ArrayList;
import java.util.List;

@Controller
public class ChatUIController {

    private final ChatModel chatModel;

    public ChatUIController(ChatModel chatModel) {
        this.chatModel = chatModel;
    }

    @GetMapping("/chat")
    public String showChat(Model model, HttpSession session) {
        List<Message> chatHistory = (List<Message>) session.getAttribute("chatHistory");
        if (chatHistory == null) {
            chatHistory = new ArrayList<>();
        }
        model.addAttribute("chatHistory", chatHistory);
        return "chat";
    }

    @PostMapping("/chat/send")
    public String sendMessage(@RequestParam("message") String userMessage, HttpSession session) {
        List<Message> chatHistory = (List<Message>) session.getAttribute("chatHistory");
        if (chatHistory == null) {
            chatHistory = new ArrayList<>();
        }

        // Add user message
        chatHistory.add(new Message("user", userMessage));

        // Get model response
        String botResponse = chatModel.call(userMessage);

        // Add bot response
        chatHistory.add(new Message("bot", botResponse));

        // Update session
        session.setAttribute("chatHistory", chatHistory);

        return "redirect:/chat";
    }
}
