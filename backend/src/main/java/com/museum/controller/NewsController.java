package com.museum.controller;

import com.museum.entity.News;
import com.museum.service.NewsService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class NewsController {
    @Autowired
    private NewsService newsService;
    
    @GetMapping("/museums/{museumId}/news")
    public ResponseEntity<List<News>> list(@PathVariable Long museumId) {
        return ResponseEntity.ok(newsService.findByMuseumId(museumId));
    }
    
    @PostMapping("/museums/{museumId}/news")
    public ResponseEntity<News> create(@PathVariable Long museumId, @RequestBody News news) {
        news.setMuseumId(museumId);
        return ResponseEntity.ok(newsService.save(news));
    }
    
    @DeleteMapping("/news/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        newsService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}
