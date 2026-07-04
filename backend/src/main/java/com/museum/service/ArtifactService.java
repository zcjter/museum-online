package com.museum.service;

import com.museum.entity.Artifact;
import com.museum.repository.ArtifactRepository;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Service;
import java.util.List;
import java.util.Optional;

@Service
public class ArtifactService {
    @Autowired
    private ArtifactRepository artifactRepository;
    
    public List<Artifact> findByMuseumId(Long museumId) {
        return artifactRepository.findByMuseumId(museumId);
    }
    
    public Optional<Artifact> findById(Long id) {
        return artifactRepository.findById(id);
    }
    
    public Artifact save(Artifact artifact) {
        return artifactRepository.save(artifact);
    }
    
    public void deleteById(Long id) {
        artifactRepository.deleteById(id);
    }
}