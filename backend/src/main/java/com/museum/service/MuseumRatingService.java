package com.museum.service;

import com.museum.entity.MuseumRating;
import com.museum.repository.MuseumRatingRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;

@Service
public class MuseumRatingService {
    @Autowired
    private MuseumRatingRepository ratingRepository;
    
    public List<MuseumRating> findByMuseumId(Long museumId) {
        return ratingRepository.findByMuseumIdOrderByCreateTimeDesc(museumId);
    }
    
    public MuseumRating save(MuseumRating rating) {
        return ratingRepository.save(rating);
    }
    
    public void deleteById(Long id) {
        ratingRepository.deleteById(id);
    }
}
