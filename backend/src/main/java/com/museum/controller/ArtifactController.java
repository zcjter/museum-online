package com.museum.controller;

import com.museum.entity.Artifact;
import com.museum.service.ArtifactService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;
import java.util.List;

@RestController
@RequestMapping("/api")
@CrossOrigin(origins = "*")
public class ArtifactController {
    @Autowired
    private ArtifactService artifactService;
    
    @GetMapping("/museums/{museumId}/artifacts")
    public ResponseEntity<List<Artifact>> list(@PathVariable Long museumId) {
        List<Artifact> artifacts = artifactService.findByMuseumId(museumId);
        return ResponseEntity.ok(artifacts);
    }
    
    @GetMapping("/artifact/{id}")
    public ResponseEntity<Artifact> getById(@PathVariable Long id) {
        return artifactService.findById(id)
                .map(ResponseEntity::ok)
                .orElse(ResponseEntity.notFound().build());
    }
    
    @PostMapping("/museums/{museumId}/artifacts")
    public ResponseEntity<Artifact> create(@PathVariable Long museumId, @RequestBody Artifact artifact) {
        artifact.setMuseumId(museumId);
        Artifact saved = artifactService.save(artifact);
        return ResponseEntity.ok(saved);
    }
    
    @PutMapping("/artifacts/{id}")
    public ResponseEntity<Artifact> update(@PathVariable Long id, @RequestBody Artifact artifact) {
        artifact.setId(id);
        Artifact saved = artifactService.save(artifact);
        return ResponseEntity.ok(saved);
    }
    
    @DeleteMapping("/artifacts/{id}")
    public ResponseEntity<Void> delete(@PathVariable Long id) {
        artifactService.deleteById(id);
        return ResponseEntity.ok().build();
    }
}