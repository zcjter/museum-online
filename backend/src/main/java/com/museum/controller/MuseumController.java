package com.museum.controller;

import com.museum.entity.Museum;
import com.museum.service.MuseumService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api/museums")
@CrossOrigin(origins = "*")
public class MuseumController {
    @Autowired
    private MuseumService museumService;
    
    @GetMapping
    public ResponseEntity<List<Museum>> list(@RequestParam(required = false) String keyword) {
        List<Museum> museums = museumService.search(keyword);
        return ResponseEntity.ok(museums);
    }
    
    @GetMapping("/{id}")
    public ResponseEntity<Museum> getById(@PathVariable Long id) {
        return museumService.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    
    @PostMapping
    public ResponseEntity<Museum> create(@RequestBody Museum museum) {
        Museum saved = museumService.save(museum);
        return ResponseEntity.ok(saved);
    }
    
    @PutMapping("/{id}")
    public ResponseEntity<Museum> update(@PathVariable Long id, @RequestBody Museum museum) {
        museum.setId(id);
        Museum saved = museumService.save(museum);
        return ResponseEntity.ok(saved);
    }
    
    @DeleteMapping("/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        museumService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}