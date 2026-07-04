package com.museum.controller;

import com.museum.entity.Review;
import com.museum.service.ReviewService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class ReviewController {
    @Autowired
    private ReviewService reviewService;
    
    @GetMapping("/artifacts/{artifactId}/reviews")
    public ResponseEntity<List<Review>> list(@PathVariable Long artifactId) {
        List<Review> reviews = reviewService.findByArtifactId(artifactId);
        return ResponseEntity.ok(reviews);
    }
    
    @PostMapping("/artifacts/{artifactId}/reviews")
    public ResponseEntity<Review> create(@PathVariable Long artifactId, @RequestBody Review review) {
        review.setArtifactId(artifactId);
        Review saved = reviewService.save(review);
        return ResponseEntity.ok(saved);
    }
    
    @DeleteMapping("/reviews/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        reviewService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}
