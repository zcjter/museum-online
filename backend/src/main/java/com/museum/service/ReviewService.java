package com.museum.service;

import com.museum.entity.Review;
import com.museum.repository.ReviewRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class ReviewService {
    @Autowired
    private ReviewRepository reviewRepository;
    
    public List<Review> findByArtifactId(Long artifactId) {
        return reviewRepository.findByArtifactIdOrderByCreateTimeDesc(artifactId);
    }
    
    public Review save(Review review) {
        return reviewRepository.save(review);
    }
    
    public void deleteById(Long id) {
        reviewRepository.deleteById(id);
    }
}
