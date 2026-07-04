package com.museum.controller;

import com.museum.entity.MuseumRating;
import com.museum.service.MuseumRatingService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class RatingController {
    @Autowired
    private MuseumRatingService ratingService;
    
    @GetMapping("/museums/{museumId}/ratings")
    public ResponseEntity<List<MuseumRating>> list(@PathVariable Long museumId) {
        return ResponseEntity.ok(ratingService.findByMuseumId(museumId));
    }
    
    @PostMapping("/museums/{museumId}/ratings")
    public ResponseEntity<MuseumRating> create(@PathVariable Long museumId, @RequestBody MuseumRating rating) {
        rating.setMuseumId(museumId);
        return ResponseEntity.ok(ratingService.save(rating));
    }
    
    @DeleteMapping("/ratings/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        ratingService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}
