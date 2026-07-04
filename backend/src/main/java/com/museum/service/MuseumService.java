package com.museum.service;

import com.museum.entity.Museum;
import com.museum.repository.MuseumRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class MuseumService {
    @Autowired
    private MuseumRepository museumRepository;
    
    public List<Museum> findAll() {
        return museumRepository.findAll();
    }
    
    public List<Museum> search(String keyword) {
        if (keyword == null || keyword.trim().isEmpty()) {
            return museumRepository.findAll();
        }
        return museumRepository.searchByName(keyword);
    }
    
    public Optional<Museum> findById(Long id) {
        return museumRepository.findById(id);
    }
    
    public Museum save(Museum museum) {
        return museumRepository.save(museum);
    }
    
    public void deleteById(Long id) {
        museumRepository.deleteById(id);
    }
}