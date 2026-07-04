package com.museum.entity;

import lombok.Data;
import javax.persistence.*;
import java.util.Date;

@Data
@Entity
@Table(name = "museum_rating")
public class MuseumRating {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    
    @Column(nullable = false)
    private Long museumId;
    
    private Long userId;
    
    private String username;
    
    @Column(nullable = false)
    private Integer rating;  // 1-5
    
    private String comment;
    
    @Temporal(TemporalType.TIMESTAMP)
    private Date createTime = new Date();
}
